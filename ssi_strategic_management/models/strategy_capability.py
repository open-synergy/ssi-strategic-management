# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import fields, models


class StrategyCapability(models.Model):
    """Represents a capability of the organization.

    A capability is something the organization must be able to do to
    deliver its strategy, for example teaching or financial governance.
    It is master data shared by every strategic plan of the company.
    Each plan assesses a capability on a 0 to 4 scale through
    capability assessments, and the capability is linked both ways to
    the objectives and the initiatives that rely on it or build it.
    """

    _name = "strategy_capability"
    _inherit = ["mixin.master_data"]
    _description = "Strategy Capability"

    description = fields.Text(
        string="Description",
        help="What the organization must be able to do for this "
        "capability. The internal note stays available for remarks.",
    )
    department_id = fields.Many2one(
        string="Department",
        comodel_name="hr.department",
        ondelete="restrict",
        help="Department that is responsible for this capability.",
    )
    objective_ids = fields.Many2many(
        string="Objectives",
        comodel_name="strategy_objective",
        relation="rel_strategy_capability_2_objective",
        column1="capability_id",
        column2="objective_id",
        help="Objectives that rely on this capability.",
    )
    initiative_ids = fields.Many2many(
        string="Initiatives",
        comodel_name="strategy_initiative",
        relation="rel_strategy_capability_2_initiative",
        column1="capability_id",
        column2="initiative_id",
        help="Initiatives that build this capability.",
    )
    assessment_ids = fields.One2many(
        string="Assessments",
        comodel_name="strategy_capability.assessment",
        inverse_name="capability_id",
        readonly=True,
        help="Assessments of this capability, one per plan and date.",
    )
