# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

# HttpSavepointCase -- NOT HttpCase. In 14.0 only SavepointCase prepares
# ``cls.env`` in ``setUpClass``, which is where every work instruction
# Pre-Condition below is built.
from odoo.tests import HttpSavepointCase, tagged


@tagged("post_install", "-at_install")
class TestUiStrategyReviewAction(HttpSavepointCase):
    """Tour tests for the ``strategy_review.action`` work instructions."""

    @classmethod
    def setUpClass(cls):
        """Create one review with a snapshot line to hang the action on.

        ``base.user_admin`` is a member of the validator and ``all``
        groups of the review through ``security/res_groups``, so it can
        run the tour and see the fixture. The review gets an explicit
        ``user_id`` so that the record rule
        ``strategy_review_internal_user_rule`` cannot hide it from the
        tour session. The KPI carries a literal name so the tour can
        pick the snapshot line in the dropdown, and the review is the
        only one in the database that has such a line.
        """
        super().setUpClass()
        cls.admin = cls.env.ref("base.user_admin")
        plan_type = (
            cls.env["strategy_plan_type"]
            .with_user(cls.admin)
            .create({"name": "Tour Review Action Plan Type", "code": "TOURRAPT"})
        )
        plan = (
            cls.env["strategy_plan"]
            .with_user(cls.admin)
            .create(
                {
                    "title": "Fixture plan",
                    "type_id": plan_type.id,
                    "date_start": "2026-01-01",
                    "date_end": "2026-12-31",
                    "user_id": cls.admin.id,
                }
            )
        )
        plan.invalidate_cache()
        plan.with_user(cls.admin).with_context(bypass_policy_check=True).action_open()
        department = (
            cls.env["hr.department"]
            .with_user(cls.admin)
            .create({"name": "Tour Review Action Department"})
        )
        objective = (
            cls.env["strategy_objective"]
            .with_user(cls.admin)
            .create(
                {
                    "title": "Fixture objective",
                    "plan_id": plan.id,
                    "department_id": department.id,
                    "perspective_id": cls.env.ref(
                        "ssi_strategic_management.strategy_perspective_financial"
                    ).id,
                    "user_id": cls.admin.id,
                }
            )
        )
        measure = (
            cls.env["strategy_measure"]
            .sudo()
            .create(
                {
                    "name": "Tour Review Action Measure",
                    "code": "TOURRAM",
                    "polarity": "higher",
                    "aggregation": "sum",
                }
            )
        )
        kpi = (
            cls.env["strategy_kpi"]
            .sudo()
            .create(
                {
                    "objective_id": objective.id,
                    "measure_id": measure.id,
                    "name": "Tour Review Action KPI",
                    "weight": 100.0,
                }
            )
        )
        cls.env["strategy_kpi.target"].sudo().create(
            {
                "kpi_id": kpi.id,
                "date_start": "2026-01-01",
                "date_end": "2026-03-31",
                "target": 100.0,
            }
        )
        cls.review = (
            cls.env["strategy_review"]
            .with_user(cls.admin)
            .create(
                {
                    "title": "Fixture review",
                    "plan_id": plan.id,
                    "date_start": "2026-01-01",
                    "date_end": "2026-03-31",
                    "user_id": cls.admin.id,
                }
            )
        )
        cls.review.invalidate_cache()
        cls.review.with_user(cls.admin).action_take_snapshot()

    def test_create(self):
        """Run the create tour for ``strategy_review.action``.

        IK: docs/strategy_review_action/01-create.md
        """
        self.start_tour(
            "/web",
            "ssi_strategic_management_strategy_review_action_create",
            login="admin",
        )
