# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import fields, models


class StrategyEvidenceLevel(models.Model):
    """Represents a level of evidence of a claim.

    An evidence level states how strong the proof behind a realization
    or a result is, from E0 (no actual evidence yet) upward. It is
    master data shared by every strategic plan of the company; the
    ``sequence`` orders the levels from the weakest to the strongest.
    """

    _name = "strategy_evidence_level"
    _inherit = ["mixin.master_data"]
    _description = "Strategy Evidence Level"
    _order = "sequence, id"

    sequence = fields.Integer(
        string="Sequence",
        default=10,
        help="Order of the evidence level. Lower values are weaker "
        "evidence and appear first.",
    )
