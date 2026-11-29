# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


class StrategyInitiativeLogicLine(models.Model):
    """Represents one stage of the logic model of a strategic initiative.

    The logic model is a chain of seven stages, from the input that goes
    into the work to its contribution to the North Star. Every line
    describes one stage, may state the assumption behind it and may point
    to a KPI or an outcome that is inside the scope of the initiative.
    """

    _name = "strategy_initiative.logic_line"
    _description = "Strategy Initiative - Logic Line"
    _order = "initiative_id, sequence, id"

    initiative_id = fields.Many2one(
        string="Initiative",
        comodel_name="strategy_initiative",
        required=True,
        ondelete="cascade",
        help="Initiative that this logic line belongs to.",
    )
    sequence = fields.Integer(
        string="Sequence",
        default=10,
        help="Order of the line inside the logic model of the initiative.",
    )
    stage = fields.Selection(
        string="Stage",
        selection=[
            ("input", "Input"),
            ("activity", "Activity"),
            ("output", "Output"),
            ("practice_change", "Practice Change"),
            ("short_outcome", "Short-Term Outcome"),
            ("sustained_outcome", "Sustained Outcome"),
            ("north_star_contribution", "North Star Contribution"),
        ],
        required=True,
        help="Stage of the logic model that this line describes, from "
        "the input of the work to its contribution to the North Star.",
    )
    description = fields.Text(
        string="Description",
        required=True,
        help="What happens at this stage of the logic model.",
    )
    kpi_id = fields.Many2one(
        string="KPI",
        comodel_name="strategy_kpi",
        ondelete="set null",
        help="KPI that measures this stage. It must be one of the KPIs "
        "of the initiative.",
    )
    outcome_id = fields.Many2one(
        string="Outcome",
        comodel_name="strategy_outcome",
        ondelete="set null",
        help="Outcome that this stage leads to. It must belong to one of "
        "the objectives of the initiative.",
    )
    assumption = fields.Text(
        string="Assumption",
        help="Assumption that has to hold for this stage to lead to the " "next one.",
    )

    @api.constrains("kpi_id", "initiative_id")
    def _check_kpi_scope(self):
        """Require the KPI to be one of the KPIs of the initiative.

        :raises ValidationError: when the condition method returns False
        """
        for record in self.sudo():
            if not record._check_kpi_scope_condition():
                error_message = """
Context: Create or update initiative logic line
Database ID: %s
Problem: The KPI must be one of the KPIs of the initiative.
Solution: Select a KPI of the initiative or clear the KPI
""" % (
                    record.id,
                )
                raise ValidationError(_(error_message))

    def _check_kpi_scope_condition(self):
        """Tell whether the KPI is inside the scope of the initiative.

        Extension point: override to relax or tighten the rule.

        :return: True when there is no KPI or the KPI is one of the
            KPIs of the initiative
        """
        self.ensure_one()
        if not self.kpi_id:
            return True
        return self.kpi_id in self.initiative_id.kpi_ids

    @api.constrains("outcome_id", "initiative_id")
    def _check_outcome_scope(self):
        """Require the outcome to belong to an objective of the initiative.

        :raises ValidationError: when the condition method returns False
        """
        for record in self.sudo():
            if not record._check_outcome_scope_condition():
                error_message = """
Context: Create or update initiative logic line
Database ID: %s
Problem: The outcome must belong to one of the objectives of the initiative.
Solution: Select an outcome of an objective of the initiative or clear the outcome
""" % (
                    record.id,
                )
                raise ValidationError(_(error_message))

    def _check_outcome_scope_condition(self):
        """Tell whether the outcome is inside the scope of the initiative.

        Extension point: override to relax or tighten the rule.

        :return: True when there is no outcome or its objective is one
            of the objectives of the initiative
        """
        self.ensure_one()
        if not self.outcome_id:
            return True
        return self.outcome_id.objective_id in self.initiative_id.objective_ids
