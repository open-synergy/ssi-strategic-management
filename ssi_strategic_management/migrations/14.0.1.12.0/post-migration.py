# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
#
# Migration: 14.0.1.11.0 -> 14.0.1.12.0
#
# Changes: the cause and effect links between objectives move from the
#          plain many2many table ``rel_strategy_objective_2_influence``
#          to the model ``strategy_objective.influence``. Every old
#          link becomes a record with the status ``hypothesis``.

import logging

from openupgradelib import openupgrade

_logger = logging.getLogger(__name__)

OLD_TABLE = "rel_strategy_objective_2_influence"
NEW_TABLE = "strategy_objective_influence"


@openupgrade.migrate()
def migrate(env, version):
    """Turn the old influence links into hypothesis records.

    Every row of the old relation table without a matching record gets
    one influence record, then the old table and its model relation
    record are removed. The script can run twice: the second run finds
    no table and does nothing.

    :param env: the migration environment
    :param version: the version being migrated to (unused)
    :return: nothing; creates influence records and drops the old table
    """
    cr = env.cr
    if not openupgrade.table_exists(cr, OLD_TABLE):
        _logger.info("Table %s not found, nothing to migrate.", OLD_TABLE)
        return
    openupgrade.logged_query(
        cr,
        """
        INSERT INTO %(new)s (
            source_objective_id, target_objective_id, plan_id, status,
            create_uid, create_date, write_uid, write_date
        )
        SELECT
            rel.objective_id, rel.influenced_objective_id,
            objective.plan_id, 'hypothesis',
            1, NOW() AT TIME ZONE 'UTC', 1, NOW() AT TIME ZONE 'UTC'
        FROM %(old)s rel
        JOIN strategy_objective objective ON objective.id = rel.objective_id
        WHERE NOT EXISTS (
            SELECT 1 FROM %(new)s influence
            WHERE influence.source_objective_id = rel.objective_id
            AND influence.target_objective_id = rel.influenced_objective_id
        )
        """
        % {"new": NEW_TABLE, "old": OLD_TABLE},
    )
    openupgrade.logged_query(cr, "DROP TABLE %s" % OLD_TABLE)
    openupgrade.logged_query(
        cr,
        "DELETE FROM ir_model_relation WHERE name = %s",
        (OLD_TABLE,),
    )
