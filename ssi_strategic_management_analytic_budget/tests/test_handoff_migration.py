# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

import importlib.util
import os

from odoo_yaml_test import YamlTransactionCase

from odoo.modules.module import get_module_path
from odoo.tests import tagged

MODULE = "ssi_strategic_management_analytic_budget"
NEW_MODULE = "ssi_portfolio_management_analytic_budget"
MODEL = "strategy_initiative"


@tagged("post_install", "-at_install")
class TestHandoffMigration(YamlTransactionCase):
    """Cover the migration script of version 14.0.2.0.0.

    The script hands the initiative fields over to the portfolio glue
    module. It is loaded from its file, which the YAML runner cannot do.
    """

    def _load_script(self):
        """Load the pre-migration script of version 14.0.2.0.0.

        Pure Python because of P10 and L-11: the script must be loaded
        from its file, which ``EVAL:`` cannot do.

        :return: the loaded module
        """
        path = os.path.join(
            get_module_path(MODULE),
            "migrations",
            "14.0.2.0.0",
            "pre-migration.py",
        )
        spec = importlib.util.spec_from_file_location(
            "ssi_strategic_management_analytic_budget_pre_migration", path
        )
        script = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(script)
        return script

    def _plant(self):
        """Store old field and selection rows owned by this module.

        :return: None
        """
        cr = self.env.cr
        cr.execute("SELECT id FROM ir_model WHERE model = %s", (MODEL,))
        row = cr.fetchone()
        if not row:
            # The model left the module that owned it, so no row remains.
            cr.execute(
                'INSERT INTO ir_model (model, name, state, transient, "order") '
                "VALUES (%s, %s, 'base', false, 'id') RETURNING id",
                (MODEL, MODEL),
            )
            row = cr.fetchone()
        model_id = row[0]
        cr.execute(
            "DELETE FROM ir_model_data WHERE module IN %s "
            "AND model IN ('ir.model.fields', 'ir.model.fields.selection') "
            "AND name LIKE %s",
            ((MODULE, NEW_MODULE), "%handoff_test%"),
        )
        for name in ("analytic_account_id", "cost_category"):
            cr.execute(
                "SELECT id FROM ir_model_fields WHERE model = %s AND name = %s",
                (MODEL, name),
            )
            row = cr.fetchone()
            if not row:
                cr.execute(
                    "INSERT INTO ir_model_fields "
                    "(name, model, model_id, field_description, ttype, state) "
                    "VALUES (%s, %s, %s, %s, 'selection', 'base') RETURNING id",
                    (name, MODEL, model_id, name),
                )
                row = cr.fetchone()
            self.field_ids[name] = row[0]
            self._plant_data("ir.model.fields", "field_handoff_test_" + name, row[0])
        cr.execute(
            "INSERT INTO ir_model_fields_selection "
            "(field_id, value, name, sequence) "
            "VALUES (%s, 'core_service', 'Core Service', 1) RETURNING id",
            (self.field_ids["cost_category"],),
        )
        self.selection_id = cr.fetchone()[0]
        self._plant_data(
            "ir.model.fields.selection",
            "selection_handoff_test_core_service",
            self.selection_id,
        )

    def _plant_data(self, model, name, res_id):
        """Create one ``ir_model_data`` row owned by the old module.

        :param model: the model of the described record
        :param name: the external identifier name
        :param res_id: the id of the described record
        :return: None
        """
        self.env.cr.execute(
            "INSERT INTO ir_model_data (module, name, model, res_id) "
            "VALUES (%s, %s, %s, %s)",
            (MODULE, name, model, res_id),
        )

    def _owners(self):
        """Return the modules that own the planted external identifiers.

        :return: sorted list of module names
        """
        self.env.cr.execute(
            "SELECT module FROM ir_model_data WHERE name LIKE %s "
            "ORDER BY module, name",
            ("%handoff_test%",),
        )
        return [row[0] for row in self.env.cr.fetchall()]

    def test_handoff_and_idempotent(self):
        """Move the planted identifiers, also on a second run.

        Pure Python because of P10 and L-11: the script is loaded from
        its file.
        """
        self.field_ids = {}
        script = self._load_script()
        self._plant()
        self.assertEqual(self._owners(), [MODULE] * 3)
        script.migrate(self.env.cr, "14.0.1.2.0")
        self.assertEqual(self._owners(), [NEW_MODULE] * 3)
        script.migrate(self.env.cr, "14.0.1.2.0")
        self.assertEqual(self._owners(), [NEW_MODULE] * 3)

    def test_missing_model_is_skipped(self):
        """Run without the portfolio component model, without error.

        Pure Python because of P10 and L-11: the script is loaded from
        its file.
        """
        cr = self.env.cr
        cr.execute("SELECT 1 FROM ir_model WHERE model = 'portfolio_component'")
        if cr.fetchone():
            self.skipTest("portfolio_component is installed")
        self._load_script().migrate(cr, "14.0.1.2.0")
