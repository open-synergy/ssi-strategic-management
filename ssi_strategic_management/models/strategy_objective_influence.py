# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


class StrategyObjectiveInfluence(models.Model):
    """Represents a cause and effect link between two objectives.

    A link goes from a source objective to a target objective of the
    same plan. Like every cause and effect link of a strategy map it is
    a hypothesis at first. Evidence from the execution of the strategy
    then moves it to ``candidate`` and finally to ``proven`` or
    ``rejected``. The evidence itself is written as free text.
    """

    _name = "strategy_objective.influence"
    _description = "Strategy Objective - Influence"
    _order = "source_objective_id, id"

    source_objective_id = fields.Many2one(
        string="Source Objective",
        comodel_name="strategy_objective",
        required=True,
        ondelete="cascade",
        help="Objective that influences the target objective.",
    )
    target_objective_id = fields.Many2one(
        string="Target Objective",
        comodel_name="strategy_objective",
        required=True,
        ondelete="cascade",
        help="Objective that is influenced by the source objective.",
    )
    plan_id = fields.Many2one(
        string="Plan",
        comodel_name="strategy_plan",
        related="source_objective_id.plan_id",
        store=True,
        help="Strategy plan of the source objective.",
    )
    status = fields.Selection(
        string="Status",
        selection=[
            ("hypothesis", "Hypothesis"),
            ("candidate", "Candidate"),
            ("proven", "Proven"),
            ("rejected", "Rejected"),
        ],
        required=True,
        default="hypothesis",
        help="How far the cause and effect link is supported by "
        "evidence: Hypothesis = assumed, Candidate = first evidence "
        "found, Proven = confirmed, Rejected = refuted.",
    )
    evidence = fields.Text(
        string="Evidence",
        help="Evidence that supports or refutes this link.",
    )

    @api.constrains("source_objective_id", "target_objective_id")
    def _check_different_objectives(self):
        """Reject a link from an objective to itself.

        :raises ValidationError: when source and target are the same
        """
        for record in self.sudo():
            if record.source_objective_id == record.target_objective_id:
                error_message = (
                    _(
                        """
Context: Create or update strategy objective influence
Database ID: %s
Problem: An objective cannot influence itself.
Solution: Select a target objective other than the source objective
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)

    @api.constrains("source_objective_id", "target_objective_id")
    def _check_same_plan(self):
        """Reject a link between objectives of different plans.

        :raises ValidationError: when the two plans differ
        """
        for record in self.sudo():
            source_plan = record.source_objective_id.plan_id
            target_plan = record.target_objective_id.plan_id
            if source_plan != target_plan:
                error_message = (
                    _(
                        """
Context: Create or update strategy objective influence
Database ID: %s
Problem: Both objectives must belong to the same plan.
Solution: Select a target objective of the plan %s
"""
                    )
                    % (
                        record.id,
                        source_plan.display_name,
                    )
                )
                raise ValidationError(error_message)

    @api.constrains("source_objective_id", "target_objective_id")
    def _check_unique_pair(self):
        """Reject a second link for the same source and target pair.

        :raises ValidationError: when the pair already has a link
        """
        for record in self.sudo():
            duplicates = self.search_count(
                [
                    ("id", "!=", record.id),
                    ("source_objective_id", "=", record.source_objective_id.id),
                    ("target_objective_id", "=", record.target_objective_id.id),
                ]
            )
            if duplicates:
                error_message = (
                    _(
                        """
Context: Create or update strategy objective influence
Database ID: %s
Problem: This objective already influences the selected target.
Solution: Update the existing influence instead of adding another one
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)
