# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
#
# Migration: 14.0.1.2.0 -> 14.0.2.0.0
#
# Changes: the extension of the strategy initiative is released from
#          this module. The fields ``analytic_account_id`` and
#          ``cost_category`` are handed over to the module
#          ``ssi_portfolio_management_analytic_budget`` so that their
#          columns survive the upgrade.

import logging

from openupgradelib import openupgrade

_logger = logging.getLogger(__name__)

OLD_MODULE = "ssi_strategic_management_analytic_budget"
NEW_MODULE = "ssi_portfolio_management_analytic_budget"
MODELS = ("strategy_initiative", "portfolio_component")
FIELDS = ["analytic_account_id", "cost_category"]


@openupgrade.migrate()
def migrate(env, version):
    """Hand the initiative fields over to the portfolio glue module.

    The model may still be named ``strategy_initiative`` or already be
    renamed to ``portfolio_component``, so every name found in
    ``ir_model`` is handled. The script can run twice: the second run
    finds nothing left to move.

    :param env: the migration environment
    :param version: the version being migrated to (unused)
    :return: nothing; updates ``ir_model_data`` rows
    """
    cr = env.cr
    for model in MODELS:
        cr.execute("SELECT 1 FROM ir_model WHERE model = %s", (model,))
        if not cr.fetchone():
            _logger.info("Model %s not found, skipped.", model)
            continue
        openupgrade.update_module_moved_fields(
            cr, model, FIELDS, OLD_MODULE, NEW_MODULE
        )
        openupgrade.logged_query(
            cr,
            """
            UPDATE ir_model_data imd
            SET module = %(new_module)s
            FROM ir_model_fields_selection sel
            JOIN ir_model_fields imf ON imf.id = sel.field_id
            WHERE imd.model = 'ir.model.fields.selection'
                AND imd.res_id = sel.id
                AND imd.module = %(old_module)s
                AND imf.model = %(model)s
                AND imf.name = 'cost_category'
                AND imd.name NOT IN (
                    SELECT name FROM ir_model_data
                    WHERE module = %(new_module)s
                        AND model = 'ir.model.fields.selection'
                )
            """,
            {"new_module": NEW_MODULE, "old_module": OLD_MODULE, "model": model},
        )
