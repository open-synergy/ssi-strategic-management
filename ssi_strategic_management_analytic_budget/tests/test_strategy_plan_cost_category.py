# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from datetime import date, timedelta

from odoo_yaml_test import YamlTransactionCase
from psycopg2 import IntegrityError

from odoo.tests import tagged
from odoo.tools import mute_logger


@tagged("post_install", "-at_install")
class TestStrategyPlanCostCategory(
    YamlTransactionCase
):  # pylint: disable=too-few-public-methods
    """Cover the cost category of the initiatives and its plan summary.

    The scenarios exercise the default category of an initiative, the
    summary per category on the plan and the exclusion of cancelled
    initiatives. The required rule is checked in plain Python.
    """

    def test_strategy_plan_cost_category(self):
        """Run the default category and the plan summary scenarios."""
        self.run_yaml_scenario("test_data_strategy_plan_cost_category.yaml")

    @mute_logger("odoo.sql_db")
    def test_cost_category_required(self):
        """Reject an initiative whose cost category is emptied.

        Pure Python, trigger P5 (L-22): the required rule of the field
        is a ``NOT NULL`` constraint of the database, so the error is
        ``psycopg2.IntegrityError``, which ``expect_error`` does not
        understand. ``mute_logger("odoo.sql_db")`` silences the
        PostgreSQL error line that would otherwise fail the CI log
        check.
        """
        plan_type = self.env["strategy_plan_type"].create(
            {"name": "Cost category required type", "code": "CCREQ"}
        )
        plan = self.env["strategy_plan"].create(
            {
                "title": "Test plan title",
                "type_id": plan_type.id,
                "date_start": date.today() - timedelta(days=100),
                "date_end": date.today() + timedelta(days=100),
            }
        )
        initiative = self.env["strategy_initiative"].create(
            {
                "title": "Test initiative title",
                "plan_id": plan.id,
                "progress_method": "manual",
                "date_start": date.today() - timedelta(days=50),
                "date_end": date.today() + timedelta(days=50),
            }
        )
        self.assertEqual(initiative.cost_category, "core_service")
        with self.assertRaises(IntegrityError), self.env.cr.savepoint():
            initiative.write({"cost_category": False})
            initiative.flush()
