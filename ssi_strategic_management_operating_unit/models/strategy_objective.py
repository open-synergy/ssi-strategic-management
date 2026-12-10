# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, models
from odoo.exceptions import ValidationError


class StrategyObjective(models.Model):
    _name = "strategy_objective"
    _inherit = [
        "strategy_objective",
        "mixin.single_operating_unit",
    ]

    # Extension of the strategy objective with a single operating unit.
    # The objective takes the operating unit of its plan instead of the
    # default one of the user: on creation (unless the operating unit is
    # given explicitly) and when the plan changes on the form. When both
    # the objective and its plan have an operating unit, the two must be
    # the same.

    @api.model_create_multi
    def create(self, vals_list):
        """Create objectives that take the operating unit of the plan.

        An operating unit given in the values is kept as is, so that the
        constraint of the objective can judge it. Otherwise the objective
        takes the operating unit of its plan instead of the default
        operating unit of the user who creates it.

        :param vals_list: list of dictionaries of values for ``create()``
        :return: the created objectives
        """
        for vals in vals_list:
            if vals.get("plan_id") and "operating_unit_id" not in vals:
                plan = self.env["strategy_plan"].browse(vals["plan_id"])
                vals["operating_unit_id"] = plan.operating_unit_id.id
        return super().create(vals_list)

    @api.onchange("plan_id")
    def onchange_operating_unit_id(self):
        """Fill the operating unit with the one of the plan."""
        self.operating_unit_id = self.plan_id.operating_unit_id

    @api.constrains("operating_unit_id", "plan_id")
    def _check_operating_unit_plan(self):
        """Reject a objective whose operating unit differs from the plan.

        :raises ValidationError: when the condition method returns False
        """
        for record in self.sudo():
            if not record._check_operating_unit_plan_condition():
                error_message = (
                    _(
                        """
Context: Set the operating unit of a strategy objective
Database ID: %s
Problem: The operating unit of the objective must be the operating unit """
                        """of its plan.
Solution: Select the operating unit of the plan, or change the plan of """
                        """the objective
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)

    def _check_operating_unit_plan_condition(self):
        """Tell whether the operating unit matches the one of the plan.

        Extension point: override to relax or tighten the rule.

        :return: True when the objective or its plan has no operating
            unit, or when both have the same operating unit
        """
        self.ensure_one()
        plan_unit = self.plan_id.operating_unit_id
        if not (self.operating_unit_id and plan_unit):
            return True
        return self.operating_unit_id == plan_unit
