# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import UserError
from odoo.tools.misc import format_date


class StrategyCapabilityAssessment(models.Model):
    """Represents the assessment of a capability within a plan.

    An assessment grades a capability on the proof rubric from 0 to 4
    on a date, for one strategy plan. The grade is backed by a written
    evidence and by the level of that evidence. The level is entered by
    the assessor: it is never computed or rolled up. A capability has at
    most one assessment per plan and date.
    """

    _name = "strategy_capability.assessment"
    _description = "Strategy Capability - Assessment"
    _order = "date desc, id desc"

    capability_id = fields.Many2one(
        string="Capability",
        comodel_name="strategy_capability",
        required=True,
        ondelete="cascade",
        help="Capability that this assessment grades.",
    )
    plan_id = fields.Many2one(
        string="Plan",
        comodel_name="strategy_plan",
        required=True,
        ondelete="restrict",
        help="Strategy plan that this assessment belongs to.",
    )
    date = fields.Date(
        string="Date",
        required=True,
        default=fields.Date.context_today,
        help="Date of the assessment.",
    )
    level = fields.Selection(
        string="Level",
        selection=[
            ("0", "0 - Mandated"),
            ("1", "1 - Designed"),
            ("2", "2 - Implemented"),
            ("3", "3 - Consistent"),
            ("4", "4 - Beneficial and Sustained"),
        ],
        required=True,
        help="Proof of the capability: 0 = it is only mandated on paper, "
        "1 = it is designed, 2 = it is implemented, 3 = it is applied "
        "consistently, 4 = it delivers benefits and is sustained.",
    )
    evidence = fields.Text(
        string="Evidence",
        help="Evidence that backs the level of this assessment.",
    )
    evidence_level_id = fields.Many2one(
        string="Evidence Level",
        comodel_name="strategy_evidence_level",
        ondelete="restrict",
        help="Level of the evidence that backs this assessment.",
    )

    def name_get(self):
        """Return ``<capability name> - <assessment date>`` (en dash).

        The date follows the language of the user. Only the parts that
        are set are used; when both are empty the name is ``*<id>``.

        :return: list of ``(id, display name)`` tuples
        :rtype: list
        """
        result = []
        for record in self:
            parts = []
            if record.capability_id:
                parts.append(record.capability_id.name)
            if record.date:
                parts.append(format_date(self.env, record.date))
            name = " \u2013 ".join(parts) if parts else "*%s" % record.id
            result.append((record.id, name))
        return result

    @api.constrains("capability_id", "plan_id", "date")
    def _check_unique_assessment(self):
        """Reject a second assessment for the same capability, plan, date.

        :raises UserError: when another assessment already exists for
            the same capability, plan and date
        """
        for record in self.sudo():
            duplicate = record.search_count(
                [
                    ("id", "!=", record.id),
                    ("capability_id", "=", record.capability_id.id),
                    ("plan_id", "=", record.plan_id.id),
                    ("date", "=", record.date),
                ]
            )
            if duplicate:
                error_message = (
                    _(
                        """
Context: Create or update capability assessment
Database ID: %s
Problem: The capability is already assessed for this plan on this date.
Solution: Change the date or edit the existing assessment
"""
                    )
                    % (record.id,)
                )
                raise UserError(error_message)
