# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase
from psycopg2 import IntegrityError

from odoo.tests import tagged
from odoo.tools import mute_logger


@tagged("post_install", "-at_install")
class TestStrategyEvidenceLevelRestrict(YamlTransactionCase):
    """Cover the delete restriction of ``strategy_evidence_level``."""

    def setUp(self):
        """Create a capability assessment that uses an evidence level.

        :return: None
        """
        super().setUp()
        env = self.env
        plan_type = env["strategy_plan_type"].create(
            {
                "name": "Evidence test plan type",
                "code": "EVT%s" % env["strategy_plan_type"].search_count([]),
                "methodology": "bsc",
                "cascade_level": "department",
            }
        )
        plan = env["strategy_plan"].create(
            {
                "title": "Evidence test plan",
                "type_id": plan_type.id,
                "date_start": "2026-01-01",
                "date_end": "2026-12-31",
            }
        )
        capability = env["strategy_capability"].create(
            {"name": "Evidence test capability", "code": "EVC"}
        )
        self.level = env["strategy_evidence_level"].create(
            {"name": "Restrict level", "code": "RST", "sequence": 5}
        )
        self.assessment = env["strategy_capability.assessment"].create(
            {
                "capability_id": capability.id,
                "plan_id": plan.id,
                "level": "2",
                "evidence_level_id": self.level.id,
            }
        )

    def test_unlink_used_level_is_restricted(self):
        """Reject deleting an evidence level that an assessment uses.

        Pure Python because of P5 and L-22: ``ondelete="restrict"`` fails
        in PostgreSQL with ``IntegrityError``, which ``expect_error`` does
        not know.
        """
        with mute_logger("odoo.sql_db"):
            with self.assertRaises(IntegrityError):
                with self.env.cr.savepoint():
                    self.level.unlink()
