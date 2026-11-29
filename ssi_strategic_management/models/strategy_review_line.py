# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import api, fields, models


class StrategyReviewLine(models.Model):
    """Represents one snapshot line of a strategy review.

    A line copies the figures of an objective, of a KPI target or of an
    initiative at the time the snapshot was taken. The figures are plain
    copies, not related or computed fields, so they stay as they were
    when their sources change. Only the comment and the corrective
    action are written by the reviewers.
    """

    _name = "strategy_review.line"
    _description = "Strategy Review - Line"
    _order = "review_id, id"

    name = fields.Char(
        string="Name",
        compute="_compute_name",
        store=True,
        compute_sudo=True,
        help="Name of the line, built from its type and the objective, "
        "KPI or initiative it reviews.",
    )
    review_id = fields.Many2one(
        string="Review",
        comodel_name="strategy_review",
        required=True,
        ondelete="cascade",
        help="Review that this line belongs to.",
    )
    line_type = fields.Selection(
        string="Type",
        selection=[
            ("objective", "Objective"),
            ("kpi", "KPI"),
            ("initiative", "Initiative"),
        ],
        required=True,
        help="What this line reviews: an objective, a KPI or an " "initiative.",
    )
    objective_id = fields.Many2one(
        string="Objective",
        comodel_name="strategy_objective",
        ondelete="set null",
        help="Objective that is reviewed, or the objective of the " "reviewed KPI.",
    )
    kpi_id = fields.Many2one(
        string="KPI",
        comodel_name="strategy_kpi",
        ondelete="set null",
        help="KPI that is reviewed.",
    )
    initiative_id = fields.Many2one(
        string="Initiative",
        comodel_name="strategy_initiative",
        ondelete="set null",
        help="Initiative that is reviewed.",
    )
    target = fields.Float(
        string="Target",
        help="Target of the KPI at the time of the snapshot.",
    )
    realization = fields.Float(
        string="Realization",
        help="Realization of the KPI target at the time of the snapshot.",
    )
    score = fields.Float(
        string="Score",
        help="Score of the objective or of the KPI target at the time of "
        "the snapshot.",
    )
    progress = fields.Float(
        string="Progress (%)",
        help="Progress of the initiative at the time of the snapshot.",
    )
    health = fields.Selection(
        string="Health",
        selection=[
            ("green", "On Track"),
            ("yellow", "At Risk"),
            ("red", "Off Track"),
        ],
        help="Health of the initiative at the time of the snapshot.",
    )
    comment = fields.Text(
        string="Comment",
        help="Observation of the reviewers about this line.",
    )
    corrective_action = fields.Text(
        string="Corrective Action",
        help="Action decided to correct the gap found on this line. It "
        "can be written while the review is a draft or waiting for "
        "approval.",
    )
    action_ids = fields.One2many(
        string="Actions",
        comodel_name="strategy_review.action",
        inverse_name="line_id",
        help="Corrective actions that follow from this line, each with "
        "a type, a subject and a state.",
    )
    action_count = fields.Integer(
        string="Actions",
        compute="_compute_action_count",
        store=False,
        compute_sudo=True,
        help="Number of corrective actions that follow from this line.",
    )

    @api.depends(
        "line_type",
        "objective_id.display_name",
        "kpi_id.name",
        "initiative_id.display_name",
    )
    def _compute_name(self):
        """Build the name of the line from its type and its subject."""
        labels = dict(self._fields["line_type"].selection)
        for record in self:
            result = "/"
            subject = ""
            if record.line_type == "objective":
                subject = record.objective_id.display_name
            elif record.line_type == "kpi":
                subject = record.kpi_id.name
            elif record.line_type == "initiative":
                subject = record.initiative_id.display_name
            if record.line_type:
                result = "%s: %s" % (labels[record.line_type], subject or "")
            record.name = result

    @api.depends("action_ids")
    def _compute_action_count(self):
        """Count the corrective actions of the line."""
        for record in self:
            result = len(record.action_ids)
            record.action_count = result

    def action_open_corrective_actions(self):
        """Open the corrective actions of this line.

        The window action of the Corrective Actions menu is read and
        narrowed to this line. The default values of its context tie
        every action created from there to the line and to the
        objective, KPI or initiative that the line reviews.

        :return: window action dictionary that lists the actions of
            the line in the current window, so that the breadcrumb
            leads back to the review
        :rtype: dict
        """
        self.ensure_one()
        action = self.env["ir.actions.act_window"]._for_xml_id(
            "ssi_strategic_management.strategy_review_corrective_action_action"
        )
        action.update(
            {
                "domain": [("line_id", "=", self.id)],
                "context": {
                    "default_line_id": self.id,
                    "default_objective_id": self.objective_id.id,
                    "default_kpi_id": self.kpi_id.id,
                    "default_initiative_id": self.initiative_id.id,
                },
                "target": "current",
            }
        )
        return action
