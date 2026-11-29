# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestStrategyEvidenceLevel(
    YamlTransactionCase
):  # pylint: disable=too-few-public-methods
    """Cover the ``strategy_evidence_level`` model.

    The scenarios exercise the default E0 level, the create flow of a
    configurator user, the duplicate code rule, the read-only access of
    any internal user (read allowed; create, write and unlink denied)
    and the evidence level of milestones and measurements.
    """

    def test_strategy_evidence_level(self):
        """Run the Evidence Level data, access and usage scenarios."""
        self.run_yaml_scenario("test_data_strategy_evidence_level.yaml")
