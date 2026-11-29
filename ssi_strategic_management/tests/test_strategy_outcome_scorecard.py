# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestStrategyOutcomeScorecard(
    YamlTransactionCase
):  # pylint: disable=too-few-public-methods
    """Cover the outcome layer and the scorecard flag of the KPIs.

    The scenarios exercise the score rollup and the KPI weight check that
    count only the KPIs in the scorecard, the rule that a scorecard KPI
    needs an active measure, the link between a KPI and an outcome of its
    own objective and the defaults of the new measure and KPI fields.
    """

    def test_strategy_outcome_scorecard(self):
        """Run the outcome and scorecard scenarios."""
        self.run_yaml_scenario("test_data_strategy_outcome_scorecard.yaml")
