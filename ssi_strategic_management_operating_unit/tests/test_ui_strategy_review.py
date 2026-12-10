# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

# HttpSavepointCase -- NOT HttpCase. In 14.0 only SavepointCase prepares
# ``cls.env`` in ``setUpClass``, which this tour does not need, but the
# base class stays the one of the other tour tests of the repository.
from odoo.tests import HttpSavepointCase, tagged


@tagged("post_install", "-at_install")
class TestUiReviewOperatingUnit(HttpSavepointCase):
    """Tour test for the operating unit field of the strategy review.

    The tour needs no fixture: it opens the create form and checks the
    field. ``base.user_admin`` belongs to the Manager of Operating Units
    group, which implies the Multiple Operating Unit group that shows the
    field.
    """

    def test_create(self):
        """Run the create tour for ``strategy_review``.

        IK: docs/strategy_review/01-create.md
        """
        self.start_tour(
            "/web",
            "ssi_strategic_management_operating_unit_strategy_review_create",
            login="admin",
        )
