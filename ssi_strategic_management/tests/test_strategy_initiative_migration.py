# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

import importlib.util
import os

from odoo_yaml_test import YamlTransactionCase

from odoo.modules.module import get_module_path
from odoo.tests import tagged

MODULE = "ssi_strategic_management"
CORE = "ssi_portfolio_management"
GLUE = "ssi_portfolio_management_strategic_management"
LEGACY = "openupgrade_legacy_14_0_"
ROWS = 10


@tagged("post_install", "-at_install")
class TestStrategyInitiativeMigration(YamlTransactionCase):
    """Cover the migration script of version 14.0.2.0.0.

    The script moves the initiatives to the portfolio components. It
    renames models, tables, columns and fields, and hands the ownership
    of the moved records to the new modules. The tables of the old
    initiatives are planted in the test database, with the primary key,
    the index and the foreign keys that Odoo creates.
    """

    def setUp(self):
        """Create the objective that the planted initiatives refer to.

        :return: None
        """
        super().setUp()
        env = self.env
        plan_type = env["strategy_plan_type"].create(
            {
                "name": "Initiative migration plan type",
                "code": "INM%s" % env["strategy_plan_type"].search_count([]),
                "methodology": "bsc",
                "cascade_level": "department",
            }
        )
        department = env["hr.department"].create({"name": "Initiative Migration Dept"})
        plan = env["strategy_plan"].create(
            {
                "title": "Initiative migration plan",
                "type_id": plan_type.id,
                "date_start": "2026-01-01",
                "date_end": "2026-12-31",
            }
        )
        perspective = env.ref("ssi_strategic_management.strategy_perspective_financial")
        self.plan_type = plan_type
        self.objective = env["strategy_objective"].create(
            {
                "title": "Initiative migration objective",
                "plan_id": plan.id,
                "department_id": department.id,
                "perspective_id": perspective.id,
            }
        )
        self.group = env["res.groups"].create({"name": "Initiative migration group"})
        self.user = env["res.users"].create(
            {
                "name": "Initiative migration user",
                "login": "initiative_migration_user",
                "groups_id": [(6, 0, [self.group.id])],
            }
        )
        self.sequence = env["ir.sequence"].create({"name": "Initiative migration"})

    def _load_script(self):
        """Load the pre-migration script of version 14.0.2.0.0.

        :return: the loaded module
        """
        path = os.path.join(
            get_module_path(MODULE),
            "migrations",
            "14.0.2.0.0",
            "pre-migration.py",
        )
        spec = importlib.util.spec_from_file_location(
            "ssi_strategic_management_initiative_pre_migration", path
        )
        script = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(script)
        return script

    def _model_id(self, model):
        """Insert an ``ir_model`` row and return its id.

        :param model: the model name
        :return: the id of the new row
        """
        cr = self.env.cr
        cr.execute(
            'INSERT INTO ir_model (model, name, state, transient, "order") '
            "VALUES (%s, %s, 'base', false, 'id') RETURNING id",
            (model, model),
        )
        return cr.fetchone()[0]

    def _field_id(self, model, model_id, name, ttype, module):
        """Insert an ``ir_model_fields`` row with its XML ID.

        :param model: the model name
        :param model_id: the id of the ``ir_model`` row of the model
        :param name: the field name
        :param ttype: the field type
        :param module: the module that owns the XML ID
        :return: the id of the new field
        """
        cr = self.env.cr
        cr.execute(
            "INSERT INTO ir_model_fields "
            "(name, model, model_id, field_description, ttype, state, store) "
            "VALUES (%s, %s, %s, %s, %s, 'base', true) RETURNING id",
            (name, model, model_id, name, ttype),
        )
        field_id = cr.fetchone()[0]
        self._xmlid(
            module,
            "field_%s__%s" % (model.replace(".", "_"), name),
            "ir.model.fields",
            field_id,
        )
        return field_id

    def _xmlid(self, module, name, model, res_id):
        """Insert an ``ir_model_data`` row.

        :param module: the owner module
        :param name: the XML ID name
        :param model: the model of the record
        :param res_id: the id of the record
        :return: None
        """
        self.env.cr.execute(
            "INSERT INTO ir_model_data (module, name, model, res_id) "
            "VALUES (%s, %s, %s, %s)",
            (module, name, model, res_id),
        )

    def _selection(self, field_id, value, model, field, module):
        """Insert a selection value with its XML ID.

        :param field_id: the id of the field
        :param value: the value of the selection
        :param model: the model name
        :param field: the field name
        :param module: the module that owns the XML ID
        :return: None
        """
        cr = self.env.cr
        cr.execute(
            "INSERT INTO ir_model_fields_selection "
            "(field_id, value, name, sequence) VALUES (%s, %s, %s, 1) "
            "RETURNING id",
            (field_id, value, value),
        )
        self._xmlid(
            module,
            "selection__%s__%s__%s" % (model.replace(".", "_"), field, value),
            "ir.model.fields.selection",
            cr.fetchone()[0],
        )

    def _plant_tables(self):
        """Create the old tables the way Odoo creates them.

        Ten initiatives, a milestone and a logic line each, three
        relation tables with their primary key and index, and the
        columns that the other models had for the initiatives.

        :return: None
        """
        cr = self.env.cr
        cr.execute(
            "CREATE TABLE strategy_initiative ("
            "id SERIAL PRIMARY KEY, name VARCHAR, title VARCHAR, "
            "plan_id INTEGER, portfolio_decision VARCHAR)"
        )
        cr.execute(
            "INSERT INTO strategy_initiative (name, title, portfolio_decision) "
            "SELECT 'INI-' || n, 'Initiative ' || n, 'keep' "
            "FROM generate_series(1, %s) n",
            (ROWS,),
        )
        for table in ("milestone", "logic_line"):
            cr.execute(
                "CREATE TABLE strategy_initiative_%s ("
                "id SERIAL PRIMARY KEY, name VARCHAR, "
                "initiative_id INTEGER REFERENCES strategy_initiative(id) "
                "ON DELETE CASCADE)" % table
            )
            cr.execute(
                "INSERT INTO strategy_initiative_%s (name, initiative_id) "
                "SELECT 'row', id FROM strategy_initiative" % table
            )
        links = (
            ("rel_strategy_initiative_2_objective", "strategy_objective"),
            ("rel_strategy_initiative_2_kpi", "strategy_kpi"),
        )
        for table, _other in links:
            cr.execute(
                'CREATE TABLE "%s" (initiative_id INTEGER NOT NULL, '
                "other_id INTEGER NOT NULL, "
                "PRIMARY KEY(initiative_id, other_id))" % table
            )
            cr.execute('CREATE INDEX ON "%s" (other_id, initiative_id)' % table)
        cr.execute(
            "ALTER TABLE rel_strategy_initiative_2_objective "
            "RENAME COLUMN other_id TO objective_id"
        )
        cr.execute(
            "ALTER TABLE rel_strategy_initiative_2_kpi "
            "RENAME COLUMN other_id TO kpi_id"
        )
        cr.execute(
            "ALTER TABLE rel_strategy_initiative_2_objective ADD FOREIGN KEY "
            "(initiative_id) REFERENCES strategy_initiative(id) ON DELETE CASCADE"
        )
        cr.execute(
            "INSERT INTO rel_strategy_initiative_2_objective "
            "(initiative_id, objective_id) SELECT id, %s FROM strategy_initiative",
            (self.objective.id,),
        )
        cr.execute(
            'CREATE TABLE "rel_strategy_capability_2_initiative" '
            "(capability_id INTEGER NOT NULL, initiative_id INTEGER NOT NULL, "
            "PRIMARY KEY(capability_id, initiative_id))"
        )
        cr.execute(
            'CREATE INDEX ON "rel_strategy_capability_2_initiative" '
            "(initiative_id, capability_id)"
        )
        for table in ("strategy_review_line", "strategy_review_action"):
            cr.execute(
                "ALTER TABLE %s ADD COLUMN initiative_id INTEGER "
                "REFERENCES strategy_initiative(id) ON DELETE SET NULL" % table
            )
        cr.execute("ALTER TABLE strategy_review_line ADD COLUMN progress FLOAT")
        cr.execute("ALTER TABLE strategy_review_line ADD COLUMN health VARCHAR")
        cr.execute(
            "ALTER TABLE strategy_plan_type "
            "ADD COLUMN health_yellow_threshold FLOAT, "
            "ADD COLUMN health_red_threshold FLOAT"
        )
        cr.execute(
            "UPDATE strategy_plan_type SET health_yellow_threshold = 12, "
            "health_red_threshold = 30 WHERE id = %s",
            (self.plan_type.id,),
        )
        cr.execute(
            "CREATE TABLE x_test_model_names (id SERIAL PRIMARY KEY, "
            "model_name VARCHAR)"
        )
        cr.execute(
            "INSERT INTO x_test_model_names (model_name) VALUES "
            "('strategy_initiative'), ('strategy_initiative.milestone'), "
            "('res.partner')"
        )

    def _plant_registry(self):
        """Plant the model, field, selection and XML ID rows.

        :return: None
        """
        cr = self.env.cr
        ids = {
            model: self._model_id(model)
            for model in (
                "strategy_initiative",
                "strategy_initiative.milestone",
                "strategy_initiative.logic_line",
                "x_test.model_names",
            )
        }
        for model in ("strategy_initiative", "strategy_initiative.milestone"):
            self._xmlid(
                MODULE,
                "model_%s" % model.replace(".", "_"),
                "ir.model",
                ids[model],
            )
        init = ids["strategy_initiative"]
        for name, ttype in (
            ("title", "char"),
            ("plan_id", "many2one"),
            ("contribution_status", "selection"),
            ("progress_method", "selection"),
        ):
            field_id = self._field_id("strategy_initiative", init, name, ttype, MODULE)
            if name == "contribution_status":
                self._selection(
                    field_id,
                    "supports",
                    "strategy_initiative",
                    name,
                    MODULE,
                )
            if name == "progress_method":
                self._selection(
                    field_id,
                    "manual",
                    "strategy_initiative",
                    name,
                    MODULE,
                )
        milestone = ids["strategy_initiative.milestone"]
        for name in ("initiative_id", "evidence_level_id"):
            self._field_id(
                "strategy_initiative.milestone", milestone, name, "many2one", MODULE
            )
        cr.execute(
            "SELECT model, id FROM ir_model WHERE model IN %s",
            (
                (
                    "strategy_review.line",
                    "strategy_review.action",
                    "strategy_capability",
                ),
            ),
        )
        real = dict(cr.fetchall())
        self._field_id(
            "strategy_review.line",
            real["strategy_review.line"],
            "initiative_id",
            "many2one",
            MODULE,
        )
        self._field_id(
            "strategy_review.line",
            real["strategy_review.line"],
            "progress",
            "float",
            MODULE,
        )
        health = self._field_id(
            "strategy_review.line",
            real["strategy_review.line"],
            "health",
            "selection",
            MODULE,
        )
        self._selection(health, "green", "strategy_review.line", "health", MODULE)
        self._field_id(
            "strategy_review.action",
            real["strategy_review.action"],
            "initiative_id",
            "many2one",
            MODULE,
        )
        self._field_id(
            "strategy_capability",
            real["strategy_capability"],
            "initiative_ids",
            "many2many",
            MODULE,
        )
        cr.execute(
            "SELECT id FROM ir_model_fields "
            "WHERE model = 'strategy_review.line' AND name = 'line_type'"
        )
        self._selection(
            cr.fetchone()[0],
            "initiative",
            "strategy_review.line",
            "line_type",
            MODULE,
        )
        self._field_id(
            "x_test.model_names",
            ids["x_test.model_names"],
            "model_name",
            "char",
            "base",
        )
        self._xmlid(
            MODULE, "strategy_initiative_user_group", "res.groups", self.group.id
        )
        self._xmlid(
            MODULE,
            "sequence_strategy_initiative",
            "ir.sequence",
            self.sequence.id,
        )

    def _count(self, table):
        """Count the rows of a table.

        :param table: the table name
        :return: the number of rows
        """
        self.env.cr.execute('SELECT COUNT(*) FROM "%s"' % table)
        return self.env.cr.fetchone()[0]

    def _exists(self, name):
        """Tell whether a table, an index or a sequence exists.

        :param name: the name of the relation
        :return: True when ``pg_class`` has it
        """
        self.env.cr.execute("SELECT to_regclass(%s)", ('"%s"' % name,))
        return bool(self.env.cr.fetchone()[0])

    def _column(self, table, column):
        """Tell whether a column exists.

        :param table: the table name
        :param column: the column name
        :return: True when the column exists
        """
        self.env.cr.execute(
            "SELECT 1 FROM information_schema.columns "
            "WHERE table_name = %s AND column_name = %s",
            (table, column),
        )
        return bool(self.env.cr.fetchone())

    def _owner(self, name, model):
        """Return the module that owns an XML ID name.

        :param name: the XML ID name
        :param model: the model of the record
        :return: the module name, or None when the XML ID is absent
        """
        self.env.cr.execute(
            "SELECT module FROM ir_model_data WHERE name = %s AND model = %s",
            (name, model),
        )
        row = self.env.cr.fetchone()
        return row and row[0]

    def _assert_tables(self):
        """Check the tables, the columns and the index names.

        :return: None
        """
        self.assertEqual(self._count("portfolio_component"), ROWS)
        self.assertEqual(self._count("portfolio_component_milestone"), ROWS)
        self.assertEqual(self._count("portfolio_component_logic_line"), ROWS)
        self.assertEqual(self._count("rel_portfolio_component_2_objective"), ROWS)
        for old in (
            "strategy_initiative",
            "strategy_initiative_milestone",
            "strategy_initiative_logic_line",
            "rel_strategy_initiative_2_objective",
            "rel_strategy_initiative_2_kpi",
            "rel_strategy_capability_2_initiative",
        ):
            self.assertFalse(self._exists(old), old)
        for name in (
            "portfolio_component_pkey",
            "portfolio_component_id_seq",
            "rel_portfolio_component_2_objective_pkey",
            "rel_portfolio_component_2_kpi_pkey",
            "rel_strategy_capability_2_portfolio_component_pkey",
        ):
            self.assertTrue(self._exists(name), name)
        for table in (
            "portfolio_component_milestone",
            "portfolio_component_logic_line",
            "rel_portfolio_component_2_objective",
            "rel_portfolio_component_2_kpi",
            "rel_strategy_capability_2_portfolio_component",
            "strategy_review_line",
            "strategy_review_action",
        ):
            self.assertTrue(self._column(table, "component_id"), table)
            self.assertFalse(self._column(table, "initiative_id"), table)

    def _assert_ownership(self):
        """Check the owner of the models, fields and selection values.

        :return: None
        """
        self.assertEqual(self._owner("model_portfolio_component", "ir.model"), CORE)
        self.assertEqual(
            self._owner("field_portfolio_component__title", "ir.model.fields"), CORE
        )
        self.assertEqual(
            self._owner("field_portfolio_component__plan_id", "ir.model.fields"), GLUE
        )
        self.assertEqual(
            self._owner(
                "field_portfolio_component_milestone__component_id",
                "ir.model.fields",
            ),
            CORE,
        )
        self.assertEqual(
            self._owner(
                "field_portfolio_component_milestone__evidence_level_id",
                "ir.model.fields",
            ),
            GLUE,
        )
        for model, field in (
            ("strategy_review_line", "component_id"),
            ("strategy_review_line", "progress"),
            ("strategy_review_line", "health"),
            ("strategy_review_action", "component_id"),
            ("strategy_capability", "component_ids"),
        ):
            self.assertEqual(
                self._owner("field_%s__%s" % (model, field), "ir.model.fields"),
                GLUE,
                field,
            )
        selection = "ir.model.fields.selection"
        self.assertEqual(
            self._owner(
                "selection__portfolio_component__contribution_status__supports",
                selection,
            ),
            GLUE,
        )
        self.assertEqual(
            self._owner(
                "selection__portfolio_component__progress_method__manual", selection
            ),
            CORE,
        )
        self.assertEqual(
            self._owner("selection__strategy_review_line__health__green", selection),
            GLUE,
        )
        self.assertEqual(
            self._owner(
                "selection__strategy_review_line__line_type__initiative", selection
            ),
            GLUE,
        )
        self.assertEqual(
            self._owner(
                "selection__strategy_review_line__line_type__objective", selection
            ),
            MODULE,
        )

    def _assert_data(self):
        """Check the groups, the sequence, the legacy columns and names.

        :return: None
        """
        self.assertEqual(
            self._owner("portfolio_component_user_group", "res.groups"), CORE
        )
        self.assertIsNone(self._owner("strategy_initiative_user_group", "res.groups"))
        self.assertEqual(
            self._owner("sequence_portfolio_component", "ir.sequence"), CORE
        )
        self.env.cr.execute(
            "SELECT 1 FROM res_groups_users_rel WHERE gid = %s AND uid = %s",
            (self.group.id, self.user.id),
        )
        self.assertTrue(self.env.cr.fetchone())
        legacy = LEGACY + "portfolio_decision"
        self.env.cr.execute(
            'SELECT COUNT(*) FROM portfolio_component WHERE "%s" = %%s' % legacy,
            ("keep",),
        )
        self.assertEqual(self.env.cr.fetchone()[0], ROWS)
        self.assertFalse(self._column("portfolio_component", "portfolio_decision"))
        self.env.cr.execute(
            'SELECT "%shealth_yellow_threshold", "%shealth_red_threshold" '
            "FROM strategy_plan_type WHERE id = %%s" % (LEGACY, LEGACY),
            (self.plan_type.id,),
        )
        self.assertEqual(self.env.cr.fetchone(), (12.0, 30.0))
        self.assertFalse(self._column("strategy_plan_type", "health_yellow_threshold"))
        self.env.cr.execute("SELECT model_name FROM x_test_model_names ORDER BY id")
        self.assertEqual(
            [row[0] for row in self.env.cr.fetchall()],
            ["portfolio_component", "portfolio_component.milestone", "res.partner"],
        )

    def test_migration_moves_the_initiatives(self):
        """Move ten initiatives and their records, then run it again.

        Pure Python because of P10 and L-11: the script must be loaded
        from its file, which ``EVAL:`` cannot do, and the tables it
        renames must be planted with DDL.
        """
        script = self._load_script()
        self._plant_tables()
        self._plant_registry()
        script.migrate(self.env.cr, "14.0.1.15.0")
        self._assert_tables()
        self._assert_ownership()
        self._assert_data()
        script.migrate(self.env.cr, "14.0.1.15.0")
        self._assert_tables()
        self._assert_ownership()
        self._assert_data()

    def test_migration_does_nothing_without_initiatives(self):
        """Leave a new database alone.

        Pure Python because of P10 and L-11: the script must be loaded
        from its file, which ``EVAL:`` cannot do.
        """
        script = self._load_script()
        self.assertFalse(self._exists("strategy_initiative"))
        script.migrate(self.env.cr, "14.0.1.15.0")
        self.assertFalse(self._exists("portfolio_component"))

    def test_migration_refuses_to_merge_two_tables(self):
        """Stop when the new table already exists next to the old one.

        Pure Python because of P10 and L-11: the script must be loaded
        from its file, which ``EVAL:`` cannot do. Renaming would fail or
        lose data, so the script raises a clear error.
        """
        script = self._load_script()
        cr = self.env.cr
        cr.execute("CREATE TABLE strategy_initiative (id SERIAL PRIMARY KEY)")
        cr.execute("CREATE TABLE portfolio_component (id SERIAL PRIMARY KEY)")
        with self.assertRaises(RuntimeError):
            script.migrate(cr, "14.0.1.15.0")

    def test_stored_model_names_skip_sql_views(self):
        """Rename the model names in tables and skip an SQL view.

        Pure Python because of P10 and L-11: the script must be loaded
        from its file, which ``EVAL:`` cannot do, and the view must be
        planted with DDL. The view joins two tables, so PostgreSQL
        cannot update it.
        """
        script = self._load_script()
        cr = self.env.cr
        cr.execute(
            "CREATE TABLE test_migration_plain "
            "(id SERIAL PRIMARY KEY, res_model VARCHAR)"
        )
        cr.execute(
            "INSERT INTO test_migration_plain (res_model) "
            "VALUES ('strategy_initiative'), ('res.partner')"
        )
        cr.execute("CREATE TABLE test_migration_a (id SERIAL, res_model VARCHAR)")
        cr.execute("CREATE TABLE test_migration_b (id INTEGER)")
        cr.execute(
            "CREATE VIEW test_migration_view AS "
            "SELECT a.id, a.res_model FROM test_migration_a a "
            "JOIN test_migration_b b ON b.id = a.id"
        )
        for model in ("test.migration.plain", "test.migration.view"):
            model_id = self._model_id(model)
            self._field_id(model, model_id, "res_model", "char", MODULE)
        script._rename_stored_model_names(cr)
        cr.execute("SELECT res_model FROM test_migration_plain ORDER BY id")
        self.assertEqual(
            [row[0] for row in cr.fetchall()],
            ["portfolio_component", "res.partner"],
        )
