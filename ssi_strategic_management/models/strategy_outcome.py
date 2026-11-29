# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import fields, models


class StrategyOutcome(models.Model):
    """Represents an outcome that a strategy objective is meant to deliver.

    An outcome sits between an objective and its KPIs: the objective is
    broken down into short term or sustained outcomes, and each outcome
    is measured by the KPIs that point to it. The KPIs of the same
    objective that point to no outcome stay directly under the objective.
    """

    _name = "strategy_outcome"
    _description = "Strategy Outcome"
    _order = "objective_id, sequence, id"

    name = fields.Char(
        string="Name",
        required=True,
        help="Name of the outcome.",
    )
    objective_id = fields.Many2one(
        string="Objective",
        comodel_name="strategy_objective",
        required=True,
        ondelete="cascade",
        help="Strategy objective that this outcome belongs to.",
    )
    plan_id = fields.Many2one(
        string="Plan",
        related="objective_id.plan_id",
        store=True,
        compute_sudo=True,
        help="Strategy plan of the objective of this outcome.",
    )
    term = fields.Selection(
        string="Term",
        selection=[
            ("short", "Short Term"),
            ("sustained", "Sustained"),
        ],
        required=True,
        default="short",
        help="Short Term = an outcome expected within the plan period. "
        "Sustained = an outcome that has to be kept over time.",
    )
    description = fields.Text(
        string="Description",
        help="Description of the outcome.",
    )
    sequence = fields.Integer(
        string="Sequence",
        default=10,
        help="Order of the outcome among the outcomes of its objective.",
    )
    kpi_ids = fields.One2many(
        string="KPIs",
        comodel_name="strategy_kpi",
        inverse_name="outcome_id",
        help="KPIs that measure this outcome.",
    )
