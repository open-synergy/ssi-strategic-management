# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestStrategicManagementOperatingUnit(
    YamlTransactionCase
):  # pylint: disable=too-few-public-methods
    """Cover the operating unit of the plan, objective and review.

    The scenarios exercise the default operating unit of the plan, the
    operating unit that an objective or a review takes from its plan, the
    constraint between the two, and the record rules of the operating
    unit groups: the scope of the plans, objectives, reviews and their
    child models, the read-only access to the head office plan, and the
    read-only access to the KPIs, outcomes and targets of the head office
    objectives and of the objectives under the own responsibility of the
    user.
    """

    def test_strategic_management_operating_unit(self):
        """Run the operating unit scenarios of the strategic module."""
        self.run_yaml_scenario("test_data_strategic_management_operating_unit.yaml")
