# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

# HttpSavepointCase -- NOT HttpCase. In 14.0 only SavepointCase prepares
# ``cls.env`` in ``setUpClass``, which is where every work instruction
# Pre-Condition below is built.
from odoo.tests import HttpSavepointCase, tagged


@tagged("post_install", "-at_install")
class TestUiStrategyOutcome(HttpSavepointCase):
    """Tour tests for the ``strategy_outcome`` work instructions."""

    @classmethod
    def setUpClass(cls):
        """Create the objective that the create tour selects.

        The objective gets an explicit ``user_id`` so that the record
        rule of the objective cannot hide it from the tour session.
        """
        super().setUpClass()
        admin = cls.env.ref("base.user_admin")
        perspective = cls.env.ref(
            "ssi_strategic_management.strategy_perspective_financial"
        )
        plan_type = cls.env["strategy_plan_type"].create(
            {"name": "Tour Outcome Plan Type", "code": "TOUROUTPT"}
        )
        plan = cls.env["strategy_plan"].create(
            {
                "title": "Tour Outcome Plan",
                "type_id": plan_type.id,
                "date_start": "2026-01-01",
                "date_end": "2026-12-31",
                "user_id": admin.id,
            }
        )
        department = cls.env["hr.department"].create({"name": "Tour Outcome Dept"})
        # Pre-Condition 01-create.md: a Strategy Objective exists.
        cls.objective = cls.env["strategy_objective"].create(
            {
                "title": "Tour Outcome Objective",
                "plan_id": plan.id,
                "department_id": department.id,
                "perspective_id": perspective.id,
                "user_id": admin.id,
            }
        )

    def test_create(self):
        """Run the create tour for ``strategy_outcome``.

        IK: docs/strategy_outcome/01-create.md
        """
        self.start_tour(
            "/web",
            "ssi_strategic_management_strategy_outcome_create",
            login="admin",
        )
