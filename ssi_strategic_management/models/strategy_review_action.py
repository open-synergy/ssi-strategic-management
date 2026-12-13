# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


class StrategyReviewAction(models.Model):
    """Represents a corrective action decided on a review line.

    A review line can lead to several actions. Each one has a type
    (revise a target, revise a KPI, or something else), an optional
    subject (the objective or KPI it is about) and a state that tells
    whether it is still open or already done. The action only records
    the decision. It does not change the target or the KPI by itself.
    """

    _name = "strategy_review.action"
    _description = "Strategy Review - Corrective Action"
    _order = "review_id, id"

    line_id = fields.Many2one(
        string="Review Line",
        comodel_name="strategy_review.line",
        required=True,
        ondelete="cascade",
        help="Review line that this action follows from.",
    )
    review_id = fields.Many2one(
        string="Review",
        comodel_name="strategy_review",
        related="line_id.review_id",
        store=True,
        help="Review that this action belongs to.",
    )
    action_type = fields.Selection(
        string="Type",
        selection=[
            ("revise_target", "Revise Target"),
            ("revise_kpi", "Revise KPI"),
            ("other", "Other"),
        ],
        required=True,
        help="Kind of correction that is decided.",
    )
    objective_id = fields.Many2one(
        string="Objective",
        comodel_name="strategy_objective",
        ondelete="set null",
        help="Objective that this action is about.",
    )
    kpi_id = fields.Many2one(
        string="KPI",
        comodel_name="strategy_kpi",
        ondelete="set null",
        help="KPI that this action is about. Required to revise a " "target or a KPI.",
    )
    description = fields.Text(
        string="Description",
        required=True,
        help="What has to be done.",
    )
    state = fields.Selection(
        string="State",
        selection=[
            ("open", "Open"),
            ("done", "Done"),
        ],
        required=True,
        default="open",
        help="Whether the action is still to be done or already done.",
    )

    @api.constrains("action_type", "kpi_id")
    def _check_subject_required(self):
        """Require the KPI that the type is about.

        :raises ValidationError: when the KPI of the type is empty
        """
        for record in self.sudo():
            if record.action_type in ("revise_target", "revise_kpi"):
                missing = not record.kpi_id
                field_label = _("KPI")
            else:
                missing = False
            if missing:
                error_message = (
                    _(
                        """
Context: Create or update strategy review corrective action
Database ID: %s
Problem: The action type %s requires the %s field.
Solution: Select the %s of the action
"""
                    )
                    % (
                        record.id,
                        dict(record._fields["action_type"].selection)[
                            record.action_type
                        ],
                        field_label,
                        field_label,
                    )
                )
                raise ValidationError(error_message)
