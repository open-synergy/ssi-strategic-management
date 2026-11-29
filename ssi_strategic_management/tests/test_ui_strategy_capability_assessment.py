# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

# HttpSavepointCase -- NOT HttpCase. In 14.0 only SavepointCase prepares
# ``cls.env`` in ``setUpClass``, which is where the Pre-Condition below
# is built.
from odoo.tests import HttpSavepointCase, tagged


@tagged("post_install", "-at_install")
class TestUiStrategyCapabilityAssessment(HttpSavepointCase):
    """Tour tests for the ``strategy_capability.assessment`` instructions."""

    @classmethod
    def setUpClass(cls):
        """Create the capability and the plan the tour picks.

        ``base.user_admin`` belongs to the validator group of the plan,
        which implies the ``User`` group that the assessment ACL needs.
        The capability and the plan carry literal names so the tour can
        pick them in the many2one dropdowns.
        """
        super().setUpClass()
        admin = cls.env.ref("base.user_admin")
        # Pre-Condition (docs/strategy_capability_assessment/01-create.md):
        # a capability and a plan to select.
        cls.capability = cls.env["strategy_capability"].create(
            {"name": "Tour Assessment Capability", "code": "TOURASSCAP"}
        )
        plan_type = (
            cls.env["strategy_plan_type"]
            .with_user(admin)
            .create({"name": "Tour Assessment Plan Type", "code": "TOURASSPT"})
        )
        cls.plan = (
            cls.env["strategy_plan"]
            .with_user(admin)
            .create(
                {
                    "title": "Fixture plan",
                    "type_id": plan_type.id,
                    "date_start": "2026-01-01",
                    "date_end": "2026-12-31",
                    "user_id": admin.id,
                }
            )
        )
        cls.plan.sudo().write({"name": "Tour Assessment Plan"})

    def test_create(self):
        """Run the create tour for ``strategy_capability.assessment``.

        IK: docs/strategy_capability_assessment/01-create.md
        """
        self.start_tour(
            "/web",
            "ssi_strategic_management_strategy_capability_assessment_create",
            login="admin",
        )
