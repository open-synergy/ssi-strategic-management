# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestStrategyCapability(
    YamlTransactionCase
):  # pylint: disable=too-few-public-methods
    """Cover the capability and capability assessment models.

    The scenarios exercise the two-way links of a capability with
    objectives and initiatives, the data of an assessment, the rule that
    allows one assessment per capability, plan and date, and the required
    plan and level of an assessment.
    """

    def test_strategy_capability(self):
        """Run the capability and assessment scenarios."""
        self.run_yaml_scenario("test_data_strategy_capability.yaml")
