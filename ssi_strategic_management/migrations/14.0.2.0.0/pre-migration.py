# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
#
# Migration: 14.0.1.15.0 -> 14.0.2.0.0
#
# Changes: the initiative feature leaves this module and moves to the
#          module ``ssi_portfolio_management``, where an initiative
#          becomes a portfolio component. The old code is gone, so
#          nothing but this script can carry the data over. The script
#          renames the three models and their tables, renames the
#          columns and fields that pointed to an initiative, keeps the
#          values of the removed health thresholds and of the old
#          portfolio decision in legacy columns, and hands the
#          ownership of every moved model, field, selection value and
#          XML ID to the new modules. Without the handoff the cleanup
#          that runs at the end of the update would drop the tables.

import logging

from openupgradelib import openupgrade
from psycopg2 import sql

_logger = logging.getLogger(__name__)

OLD_MODULE = "ssi_strategic_management"
CORE_MODULE = "ssi_portfolio_management"
GLUE_MODULE = "ssi_portfolio_management_strategic_management"

OLD_TABLE = "strategy_initiative"
NEW_TABLE = "portfolio_component"

# (old model, new model); the table name is the model name with dots
# replaced by underscores.
MODELS = (
    ("strategy_initiative", "portfolio_component"),
    ("strategy_initiative.milestone", "portfolio_component.milestone"),
    ("strategy_initiative.logic_line", "portfolio_component.logic_line"),
)

# (old table, new table). The three relation tables come last.
TABLES = (
    ("strategy_initiative", "portfolio_component"),
    ("strategy_initiative_milestone", "portfolio_component_milestone"),
    ("strategy_initiative_logic_line", "portfolio_component_logic_line"),
    (
        "rel_strategy_initiative_2_objective",
        "rel_portfolio_component_2_objective",
    ),
    ("rel_strategy_initiative_2_kpi", "rel_portfolio_component_2_kpi"),
    (
        "rel_strategy_capability_2_initiative",
        "rel_strategy_capability_2_portfolio_component",
    ),
)

# Relation tables, under their new names, whose column ``initiative_id``
# becomes ``component_id``.
RELATION_TABLES = (
    "rel_portfolio_component_2_objective",
    "rel_portfolio_component_2_kpi",
    "rel_strategy_capability_2_portfolio_component",
)

# (model, table, old field, new field)
FIELDS = (
    (
        "portfolio_component.milestone",
        "portfolio_component_milestone",
        "initiative_id",
        "component_id",
    ),
    (
        "portfolio_component.logic_line",
        "portfolio_component_logic_line",
        "initiative_id",
        "component_id",
    ),
    (
        "strategy_review.line",
        "strategy_review_line",
        "initiative_id",
        "component_id",
    ),
    (
        "strategy_review.action",
        "strategy_review_action",
        "initiative_id",
        "component_id",
    ),
    (
        "strategy_capability",
        "strategy_capability",
        "initiative_ids",
        "component_ids",
    ),
)

# Columns that keep their values under a legacy name, because the new
# modules read them (the adoption hook of the portfolio glue).
LEGACY_COLUMNS = {
    "portfolio_component": ("portfolio_decision",),
    "strategy_plan_type": (
        "health_yellow_threshold",
        "health_red_threshold",
    ),
}

# Fields that the glue module for strategy management owns from now on:
# {model: fields}.
GLUE_FIELDS = (
    (
        "portfolio_component",
        (
            "plan_id",
            "objective_ids",
            "kpi_ids",
            "capability_ids",
            "contribution_status",
            "contribution_evidence",
        ),
    ),
    ("portfolio_component.milestone", ("evidence_level_id",)),
    ("portfolio_component.logic_line", ("kpi_id", "outcome_id")),
    ("strategy_review.line", ("component_id", "progress", "health")),
    ("strategy_review.action", ("component_id",)),
    ("strategy_capability", ("component_ids",)),
)

# Selection values of models that stay here but that the glue module
# defines from now on: (model, field, values).
GLUE_SELECTION_VALUES = (
    ("strategy_review.line", "line_type", ("initiative",)),
    (
        "strategy_review.action",
        "action_type",
        ("revise_initiative", "stop_initiative", "new_initiative"),
    ),
)

# Records whose XML ID name contains ``strategy_initiative`` and that
# move to the core module of the portfolio.
XMLIDS_TO_CORE = (
    "strategy_initiative_viewer_group",
    "strategy_initiative_user_group",
    "strategy_initiative_validator_group",
    "strategy_initiative_company_group",
    "strategy_initiative_company_child_group",
    "strategy_initiative_all_group",
    "strategy_initiative_all_access",
    "strategy_initiative_user_access",
    "strategy_initiative_milestone_all_access",
    "strategy_initiative_milestone_user_access",
    "strategy_initiative_logic_line_all_access",
    "strategy_initiative_logic_line_user_access",
    "strategy_initiative_internal_user_rule",
    "strategy_initiative_company_rule",
    "strategy_initiative_companies_rule",
    "strategy_initiative_all_rule",
    "strategy_initiative_workflow_module_category",
    "sequence_strategy_initiative",
    "sequence_template_strategy_initiative",
    "approval_template_strategy_initiative",
    "strategy_initiative_policy_template",
    "strategy_initiative_cron_health",
)

# Cross access records that move to the glue module:
# (old name, new name).
XMLIDS_TO_GLUE = (
    (
        "strategy_capability_initiative_viewer_access",
        "strategy_capability_portfolio_component_viewer_access",
    ),
    (
        "strategy_evidence_level_initiative_viewer_access",
        "strategy_evidence_level_portfolio_component_viewer_access",
    ),
)


def _xml_model(model):
    """Return the form of a model name used inside XML ID names.

    :param model: the model name, for example ``strategy_review.line``
    :return: the name with dots replaced by underscores
    """
    return model.replace(".", "_")


def _rename_models_and_tables(cr):
    """Rename the three models and every table that carries them.

    The models and the tables are renamed only when they are still
    under the old name, so a second run changes nothing.

    :param cr: the database cursor
    :return: nothing; renames models, tables, sequences and relations
    """
    if openupgrade.table_exists(cr, NEW_TABLE):
        error_message = (
            "Context: Upgrade ssi_strategic_management to 14.0.2.0.0\n"
            "Problem: Tables %s and %s both exist, so the initiatives "
            "cannot be renamed without losing data.\n"
            "Solution: Drop the empty table %s or merge it by hand, then "
            "upgrade again" % (OLD_TABLE, NEW_TABLE, NEW_TABLE)
        )
        raise RuntimeError(error_message)
    for old, new in MODELS:
        cr.execute("SELECT 1 FROM ir_model WHERE model = %s", (old,))
        if cr.fetchone():
            openupgrade.rename_models(cr, [(old, new)])
    spec = [
        (old, new)
        for old, new in TABLES
        if openupgrade.table_exists(cr, old) and not openupgrade.table_exists(cr, new)
    ]
    openupgrade.rename_tables(cr, spec)
    for old, new in TABLES:
        openupgrade.logged_query(
            cr,
            "UPDATE ir_model_relation SET name = %s WHERE name = %s",
            (new, old),
        )


def _rename_link_columns(env):
    """Rename the columns and fields that point to an initiative.

    The relation columns ``initiative_id`` become ``component_id``,
    then the fields follow, and the XML ID names of the fields follow
    the fields. Foreign key names that carry the old column name are
    renamed too, so the ORM does not add a second key.

    :param env: the migration environment
    :return: nothing; renames columns, fields and XML ID names
    """
    cr = env.cr
    for table in RELATION_TABLES:
        if openupgrade.column_exists(cr, table, "initiative_id"):
            openupgrade.rename_columns(cr, {table: [("initiative_id", "component_id")]})
    openupgrade.rename_fields(env, list(FIELDS))
    for model, table, old, new in FIELDS:
        xml_model = _xml_model(model)
        openupgrade.logged_query(
            cr,
            """
            UPDATE ir_model_data
            SET name = %s
            WHERE module = %s AND model = 'ir.model.fields' AND name = %s
            """,
            (
                "field_%s__%s" % (xml_model, new),
                OLD_MODULE,
                "field_%s__%s" % (xml_model, old),
            ),
        )
        old_key = "%s_%s_fkey" % (table, old)
        new_key = "%s_%s_fkey" % (table, new)
        cr.execute(
            "SELECT 1 FROM pg_constraint WHERE conname = %s",
            (old_key,),
        )
        if cr.fetchone():
            cr.execute(
                sql.SQL("ALTER TABLE {} RENAME CONSTRAINT {} TO {}").format(
                    sql.Identifier(table),
                    sql.Identifier(old_key),
                    sql.Identifier(new_key),
                )
            )


def _keep_legacy_columns(cr):
    """Keep the values of columns that the new modules read.

    The column is renamed to its legacy name, so the cleanup of the
    removed fields drops nothing and the new field gets a fresh column.

    :param cr: the database cursor
    :return: nothing; renames the columns
    """
    for table, columns in LEGACY_COLUMNS.items():
        for column in columns:
            legacy = openupgrade.get_legacy_name(column)
            if openupgrade.column_exists(
                cr, table, column
            ) and not openupgrade.column_exists(cr, table, legacy):
                openupgrade.rename_columns(cr, {table: [(column, legacy)]})


def _rename_selection_xmlids(cr):
    """Rename the XML IDs of the selection values of the three models.

    :param cr: the database cursor
    :return: nothing; renames ``selection__<model>__...`` XML IDs
    """
    for old, new in MODELS:
        old_prefix = "selection__%s__" % _xml_model(old)
        new_prefix = "selection__%s__" % _xml_model(new)
        openupgrade.logged_query(
            cr,
            """
            UPDATE ir_model_data
            SET name = %s || substr(name, length(%s) + 1)
            WHERE module = %s
                AND model = 'ir.model.fields.selection'
                AND left(name, length(%s)) = %s
            """,
            (new_prefix, old_prefix, OLD_MODULE, old_prefix, old_prefix),
        )


def _move_selection_xmlids(cr, model, new_module, fields=None, values=None):
    """Hand the XML IDs of selection values over to another module.

    :param cr: the database cursor
    :param model: the model whose selection values move
    :param new_module: the module that owns the values from now on
    :param fields: names of the fields to move; every field when empty
    :param values: values to move; every value when empty
    :return: nothing; updates ``ir_model_data``
    """
    query = """
        UPDATE ir_model_data imd
        SET module = %s
        FROM ir_model_fields_selection sel, ir_model_fields fld
        WHERE imd.model = 'ir.model.fields.selection'
            AND imd.res_id = sel.id
            AND imd.module = %s
            AND sel.field_id = fld.id
            AND fld.model = %s
    """
    args = [new_module, OLD_MODULE, model]
    if fields:
        query += " AND fld.name IN %s"
        args.append(tuple(fields))
    if values:
        query += " AND sel.value IN %s"
        args.append(tuple(values))
    openupgrade.logged_query(cr, query, tuple(args))


def _hand_over_ownership(cr):
    """Hand the moved models, fields and values to the new modules.

    The fields that the glue module defines go first, straight from
    this module. The models follow and take everything that is left
    to the core module. This order keeps the glue fields out of the
    core module.

    :param cr: the database cursor
    :return: nothing; updates the owner of the moved records
    """
    for model, fields in GLUE_FIELDS:
        openupgrade.update_module_moved_fields(
            cr, model, list(fields), OLD_MODULE, GLUE_MODULE
        )
        _move_selection_xmlids(cr, model, GLUE_MODULE, fields=fields)
    for model, field, values in GLUE_SELECTION_VALUES:
        _move_selection_xmlids(cr, model, GLUE_MODULE, fields=(field,), values=values)
    for _old, new in MODELS:
        openupgrade.update_module_moved_models(cr, new, OLD_MODULE, CORE_MODULE)
        _move_selection_xmlids(cr, new, CORE_MODULE)


def _rename_xmlids(cr):
    """Rename the XML IDs of groups, access, rules and templates.

    The new name is the old name with ``strategy_initiative`` replaced
    by ``portfolio_component``, and the new module owns the record.
    Views, actions and menus are not moved, the new module creates its
    own.

    :param cr: the database cursor
    :return: nothing; renames XML IDs
    """
    spec = [
        (
            "%s.%s" % (OLD_MODULE, name),
            "%s.%s" % (CORE_MODULE, name.replace(OLD_TABLE, NEW_TABLE)),
        )
        for name in XMLIDS_TO_CORE
    ]
    spec += [
        ("%s.%s" % (OLD_MODULE, old), "%s.%s" % (GLUE_MODULE, new))
        for old, new in XMLIDS_TO_GLUE
    ]
    openupgrade.rename_xmlids(cr, spec)


def _is_plain_table(cr, table):
    """Tell whether a relation is an ordinary or partitioned table.

    A view, a materialized view or a missing relation is not.

    :param cr: the database cursor
    :param table: the name of the relation
    :return: True when the relation is a table in the current schema
    """
    cr.execute(
        """
        SELECT 1
        FROM pg_class c
        JOIN pg_namespace n ON n.oid = c.relnamespace
        WHERE c.relname = %s
            AND n.nspname = current_schema()
            AND c.relkind IN ('r', 'p')
        """,
        (table,),
    )
    return bool(cr.fetchone())


def _rename_stored_model_names(cr):
    """Replace the old model names kept in stored character columns.

    Columns such as ``model``, ``model_name`` and ``res_model``, and
    columns related to a ``.model`` field, hold model names as text.
    The renaming of the models does not reach them. Relations that are
    not plain tables, such as the SQL views of the models with
    ``_auto = False``, are skipped because PostgreSQL refuses to
    update them.

    :param cr: the database cursor
    :return: nothing; updates the matching columns
    """
    cr.execute(
        """
        SELECT DISTINCT model, name
        FROM ir_model_fields
        WHERE ttype = 'char'
            AND store
            AND (
                name IN ('model', 'model_name', 'res_model')
                OR related LIKE %s
            )
        """,
        ("%.model",),
    )
    mapping = dict(MODELS)
    for model, column in cr.fetchall():
        table = openupgrade.get_model2table(model)
        if not _is_plain_table(cr, table):
            _logger.debug("Skipped %s.%s: not a plain table.", table, column)
            continue
        if not openupgrade.column_exists(cr, table, column):
            continue
        cases = sql.SQL(" ").join(
            sql.SQL("WHEN {} THEN {}").format(sql.Literal(old), sql.Literal(new))
            for old, new in mapping.items()
        )
        cr.execute(
            sql.SQL(
                "UPDATE {table} SET {col} = CASE {col} {cases} END WHERE {col} IN %s"
            ).format(
                table=sql.Identifier(table),
                col=sql.Identifier(column),
                cases=cases,
            ),
            (tuple(mapping),),
        )
        if cr.rowcount:
            _logger.info(
                "Renamed initiative model names in %s.%s on %s row(s).",
                table,
                column,
                cr.rowcount,
            )


@openupgrade.migrate()
def migrate(env, version):
    """Move the data of the initiatives to the portfolio components.

    Nothing happens when the table ``strategy_initiative`` is absent,
    which is the case on a new database and on a second run. The steps
    run in this order: rename the models and tables, rename the links
    to an initiative, keep the legacy columns, hand the ownership of the
    moved records to the new modules, rename the XML IDs, and rename
    the model names stored as text.

    :param env: the migration environment
    :param version: the version being migrated to (unused)
    :return: nothing; renames and hands over the initiative data
    """
    cr = env.cr
    if not openupgrade.table_exists(cr, OLD_TABLE):
        _logger.info("Table %s not found, nothing to migrate.", OLD_TABLE)
        return
    _rename_models_and_tables(cr)
    _rename_link_columns(env)
    _keep_legacy_columns(cr)
    _rename_selection_xmlids(cr)
    _hand_over_ownership(cr)
    _rename_xmlids(cr)
    _rename_stored_model_names(cr)
