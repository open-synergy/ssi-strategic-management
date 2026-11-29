# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from unittest import mock

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestStrategyReview(YamlTransactionCase):  # pylint: disable=too-few-public-methods
    """Cover the ``strategy_review`` model and its measurement lock.

    The scenarios exercise the snapshot of the scores, the department
    filter, the lifecycle with approval, the guards of the snapshot and
    of the confirmation, and the lock that a done review puts on the
    measurements of its period.
    """

    def test_strategy_review(self):
        """Run the snapshot and lifecycle scenarios."""
        self.run_yaml_scenario("test_data_strategy_review.yaml")

    def test_strategy_review_lock(self):
        """Run the measurement lock scenarios."""
        self.run_yaml_scenario("test_data_strategy_review_lock.yaml")

    def test_insert_form_element_switched_off(self):
        """Assert the form view is left untouched when the switch is off.

        Pure Python - trigger P6 (L-15: the YAML runner cannot patch a
        class attribute). The switch is ``True`` on the model, so the
        ``else`` path is only reachable by patching it.
        """
        review_model = self.env["strategy_review"]
        view_arch = object()
        with mock.patch.object(
            type(review_model), "_automatically_insert_view_element", False
        ):
            result = review_model._insert_form_element(view_arch)
        self.assertIs(result, view_arch)

    def test_action_open_corrective_actions(self):
        """Assert the button opens the corrective actions of the line.

        Pure Python - trigger P1 (L-01: the ``call`` action discards the
        return value, and this method only returns a window action
        dictionary).
        """
        admin = self.env.ref("base.user_admin")
        plan_type = (
            self.env["strategy_plan_type"]
            .sudo()
            .create({"name": "Open Actions Plan Type", "code": "OPENACTPT"})
        )
        plan = (
            self.env["strategy_plan"]
            .with_user(admin)
            .create(
                {
                    "title": "Open actions plan",
                    "type_id": plan_type.id,
                    "date_start": "2026-01-01",
                    "date_end": "2026-12-31",
                    "user_id": admin.id,
                }
            )
        )
        plan.invalidate_cache()
        plan.with_user(admin).with_context(bypass_policy_check=True).action_open()
        objective = (
            self.env["strategy_objective"]
            .with_user(admin)
            .create(
                {
                    "title": "Open actions objective",
                    "plan_id": plan.id,
                    "department_id": self.env["hr.department"]
                    .sudo()
                    .create({"name": "Open actions department"})
                    .id,
                    "perspective_id": self.env.ref(
                        "ssi_strategic_management.strategy_perspective_financial"
                    ).id,
                    "user_id": admin.id,
                }
            )
        )
        review = (
            self.env["strategy_review"]
            .with_user(admin)
            .create(
                {
                    "title": "Open actions review",
                    "plan_id": plan.id,
                    "date_start": "2026-01-01",
                    "date_end": "2026-03-31",
                    "user_id": admin.id,
                }
            )
        )
        line = (
            self.env["strategy_review.line"]
            .sudo()
            .create(
                {
                    "review_id": review.id,
                    "line_type": "objective",
                    "objective_id": objective.id,
                }
            )
        )
        result = line.action_open_corrective_actions()
        self.assertEqual(result["res_model"], "strategy_review.action")
        self.assertEqual(result["target"], "current")
        self.assertIn(("line_id", "=", line.id), result["domain"])
        self.assertEqual(result["context"]["default_line_id"], line.id)
        self.assertEqual(result["context"]["default_objective_id"], objective.id)
        self.assertFalse(result["context"]["default_kpi_id"])
        self.assertFalse(result["context"]["default_initiative_id"])
