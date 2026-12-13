# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import UserError, ValidationError
from odoo.osv import expression
from odoo.tools import float_compare

from odoo.addons.ssi_decorator import ssi_decorator


class StrategyObjective(models.Model):
    """Represents a strategic objective of a strategy plan.

    An objective belongs to a plan and to an organization unit (a
    department, optionally narrowed down to one employee when the plan
    type cascades down to employees). Objectives are cascaded from a
    parent objective to child objectives. A child either contributes to
    the parent (the weights of the contributing children must add up to
    100%) or only aligns with it, which is the way an OKR objective
    aligns with a Balanced Scorecard objective.

    It moves through a simple lifecycle without approval: ``draft`` ->
    ``open`` -> ``done``, with ``cancel`` available from ``draft`` and
    ``open``. The KPIs of an objective measure its achievement.
    """

    _name = "strategy_objective"
    _inherit = [
        "mixin.transaction_open",
        "mixin.transaction_done",
        "mixin.transaction_cancel",
    ]
    _description = "Strategy Objective"

    # Attributes related to add element on view automatically
    _automatically_insert_view_element = True

    # Attributes related to add element on form view automatically
    _automatically_insert_open_policy_fields = True
    _automatically_insert_open_button = True
    _automatically_insert_done_policy_fields = True
    _automatically_insert_done_button = True

    _statusbar_visible_label = "draft,open,done"

    _policy_field_order = [
        "open_ok",
        "done_ok",
        "cancel_ok",
        "restart_ok",
        "manual_number_ok",
    ]
    _header_button_order = [
        "action_open",
        "action_done",
        "%(ssi_transaction_cancel_mixin.base_select_cancel_reason_action)d",
        "action_restart",
    ]

    # Attributes related to add element on search view automatically
    _state_filter_order = [
        "dom_draft",
        "dom_open",
        "dom_done",
        "dom_cancel",
    ]

    # Sequence attribute
    _create_sequence_state = "open"

    title = fields.Char(
        string="Title",
        required=True,
        tracking=True,
        help="Short title that identifies this document. It is shown "
        "next to the document number in the document name.",
    )

    plan_id = fields.Many2one(
        string="Plan",
        comodel_name="strategy_plan",
        required=True,
        ondelete="restrict",
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Strategy plan that owns this objective.",
    )
    perspective_id = fields.Many2one(
        string="Perspective",
        comodel_name="strategy_perspective",
        ondelete="restrict",
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Balanced Scorecard perspective of this objective. Required "
        "for plans that follow the Balanced Scorecard methodology.",
    )
    department_id = fields.Many2one(
        string="Department",
        comodel_name="hr.department",
        required=True,
        ondelete="restrict",
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Department that this objective is cascaded to.",
    )
    employee_id = fields.Many2one(
        string="Employee",
        comodel_name="hr.employee",
        ondelete="restrict",
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Employee that this objective is cascaded to. Only plans "
        "whose type cascades down to employees allow it, and the employee "
        "must belong to the department of the objective.",
    )
    owner_id = fields.Many2one(
        string="Owner",
        comodel_name="hr.employee",
        ondelete="restrict",
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Employee who is accountable for achieving this objective.",
    )
    parent_id = fields.Many2one(
        string="Parent Objective",
        comodel_name="strategy_objective",
        ondelete="restrict",
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Objective that this objective is cascaded from. It must "
        "belong to the same plan or to an ancestor plan.",
    )
    child_ids = fields.One2many(
        string="Child Objectives",
        comodel_name="strategy_objective",
        inverse_name="parent_id",
        readonly=True,
        help="Objectives that are cascaded from this objective.",
    )
    cascade_method = fields.Selection(
        string="Cascade Method",
        selection=[
            ("direct", "Direct"),
            ("contributive", "Contributive"),
        ],
        required=True,
        default="contributive",
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="How this objective is derived from its parent: Direct = "
        "taken over as is, Contributive = a share of the parent "
        "objective.",
    )
    weight = fields.Float(
        string="Contribution Weight (%)",
        default=0.0,
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Share of the parent objective that this objective carries. "
        "The weights of the contributing children of one parent must add "
        "up to 100%.",
    )
    influence_ids = fields.One2many(
        string="Influences",
        comodel_name="strategy_objective.influence",
        inverse_name="source_objective_id",
        help="Cause and effect links from this objective to the "
        "objectives that it influences, with their status and evidence.",
    )
    influenced_by_ids = fields.One2many(
        string="Influenced By",
        comodel_name="strategy_objective.influence",
        inverse_name="target_objective_id",
        readonly=True,
        help="Cause and effect links from the objectives that influence "
        "this objective.",
    )
    capability_ids = fields.Many2many(
        string="Capabilities",
        comodel_name="strategy_capability",
        relation="rel_strategy_capability_2_objective",
        column1="objective_id",
        column2="capability_id",
        help="Capabilities of the organization that this objective " "relies on.",
    )
    kpi_ids = fields.One2many(
        string="KPIs",
        comodel_name="strategy_kpi",
        inverse_name="objective_id",
        help="Key performance indicators that measure this objective. "
        "Their weights must add up to 100% before the objective starts.",
    )
    outcome_ids = fields.One2many(
        string="Outcomes",
        comodel_name="strategy_outcome",
        inverse_name="objective_id",
        help="Outcomes that this objective is meant to deliver. The KPIs "
        "of the objective can be tied to them.",
    )
    unassigned_kpi_ids = fields.Many2many(
        string="KPIs without Outcome",
        comodel_name="strategy_kpi",
        compute="_compute_unassigned_kpi_ids",
        compute_sudo=True,
        help="KPIs of this objective that are not tied to an outcome. "
        "They are shown directly under the objective in the objective "
        "tree.",
    )
    objective_type = fields.Selection(
        string="Objective Type",
        related="plan_id.type_id.methodology",
        store=True,
        compute_sudo=True,
        help="Methodology of the plan type of the plan: Balanced " "Scorecard or OKR.",
    )
    contribute_to_parent = fields.Boolean(
        string="Contribute to Parent",
        compute="_compute_contribute_to_parent",
        store=True,
        readonly=False,
        help="Whether the score of this objective contributes to its "
        "parent. Balanced Scorecard objectives contribute by default, "
        "OKR objectives only align with their parent.",
    )

    @api.depends("objective_type")
    def _compute_contribute_to_parent(self):
        """Default the contribution flag from the objective type.

        Balanced Scorecard objectives contribute to their parent, OKR
        objectives do not. The value stays editable.
        """
        for record in self:
            result = record.objective_type == "bsc"
            record.contribute_to_parent = result

    kpi_portion = fields.Float(
        string="KPI Portion (%)",
        compute="_compute_kpi_portion",
        store=True,
        readonly=False,
        compute_sudo=True,
        help="Share of the objective score that comes from its KPIs, "
        "the remainder comes from its contributing child objectives. "
        "Defaults to 100 with KPIs only, 0 with contributing children "
        "only and 50 with both. The value stays editable.",
    )
    kpi_score = fields.Float(
        string="KPI Score",
        compute="_compute_score",
        store=True,
        compute_sudo=True,
        recursive=True,
        help="Weighted score of the KPIs of this objective.",
    )
    child_score = fields.Float(
        string="Child Score",
        compute="_compute_score",
        store=True,
        compute_sudo=True,
        recursive=True,
        help="Weighted score of the contributing child objectives. "
        "Cancelled children and children that only align with this "
        "objective are not counted.",
    )
    score = fields.Float(
        string="Score",
        compute="_compute_score",
        store=True,
        compute_sudo=True,
        recursive=True,
        group_operator="avg",
        help="Score of this objective: the KPI portion of the KPI score "
        "plus the remaining portion of the child score.",
    )
    score_category_range_id = fields.Many2one(
        string="Score Category",
        comodel_name="strategy_score_category.range",
        compute="_compute_score_category_range_id",
        store=True,
        compute_sudo=True,
        help="Range of the score category of the plan type that contains "
        "the score of this objective.",
    )

    @api.depends("kpi_ids", "kpi_ids.outcome_id")
    def _compute_unassigned_kpi_ids(self):
        """Collect the KPIs that are not tied to an outcome."""
        for record in self:
            record.unassigned_kpi_ids = record.kpi_ids.filtered(
                lambda r: not r.outcome_id
            )

    def _get_scorecard_kpis(self):
        """Return the KPIs of this objective that count in the scorecard.

        Extension point: override to change which KPIs are counted in the
        score and in the KPI weight check.

        :return: the ``kpi_ids`` whose ``in_scorecard`` flag is set
        """
        self.ensure_one()
        return self.kpi_ids.filtered(lambda r: r.in_scorecard)

    def _get_contributive_children(self):
        """Return the child objectives that contribute to this objective.

        :return: children that contribute to the parent and are not
            cancelled
        """
        self.ensure_one()
        return self.child_ids.filtered(
            lambda r: r.contribute_to_parent and r.state != "cancel"
        )

    @api.depends(
        "kpi_ids",
        "kpi_ids.in_scorecard",
        "child_ids.contribute_to_parent",
        "child_ids.state",
    )
    def _compute_kpi_portion(self):
        """Default the KPI portion from the KPIs and contributing children.

        100 with scorecard KPIs only (or with neither), 0 with contributing
        children only, 50 with both. Cancelled children are ignored.
        Recomputed only when the set of KPIs or of contributing
        children changes, so a value edited by the user is kept.
        """
        for record in self:
            has_kpi = bool(record._get_scorecard_kpis())
            has_child = bool(record._get_contributive_children())
            result = 100.0
            if has_kpi and has_child:
                result = 50.0
            elif has_child:
                result = 0.0
            record.kpi_portion = result

    @api.depends(
        "kpi_portion",
        "kpi_ids.score",
        "kpi_ids.weight",
        "kpi_ids.in_scorecard",
        "child_ids.score",
        "child_ids.weight",
        "child_ids.contribute_to_parent",
        "child_ids.state",
    )
    def _compute_score(self):
        """Roll up the KPI score, the child score and the objective score.

        The KPI score and the child score are the weighted sums of the
        scores of the KPIs and of the contributing child objectives. The
        score mixes both according to the KPI portion.
        """
        for record in self:
            kpi_score = 0.0
            for kpi in record._get_scorecard_kpis():
                kpi_score += kpi.score * kpi.weight / 100.0
            child_score = 0.0
            for child in record._get_contributive_children():
                child_score += child.score * child.weight / 100.0
            portion = record.kpi_portion / 100.0
            record.kpi_score = kpi_score
            record.child_score = child_score
            record.score = portion * kpi_score + (1.0 - portion) * child_score

    @api.depends(
        "score",
        "plan_id.type_id.score_category_id.range_ids.min_value",
        "plan_id.type_id.score_category_id.range_ids.max_value",
    )
    def _compute_score_category_range_id(self):
        """Pick the range of the plan type score category for the score.

        Empty when the plan type has no category or no range matches.
        """
        for record in self:
            result = False
            category = record.plan_id.type_id.score_category_id
            matching = category.range_ids.filtered(
                lambda r, score=record.score: r.min_value <= score <= r.max_value
            )
            if matching:
                result = matching[0]
            record.score_category_range_id = result

    @api.constrains("kpi_portion")
    def _check_kpi_portion(self):
        """Reject a KPI portion outside 0-100.

        :raises ValidationError: when the condition method returns False
        """
        for record in self.sudo():
            if not record._check_kpi_portion_condition():
                error_message = (
                    _(
                        """
Context: Create or update strategy objective
Database ID: %s
Problem: KPI portion must be between 0 and 100.
Solution: Change the KPI portion to a value from 0 to 100
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)

    def _check_kpi_portion_condition(self):
        """Tell whether the KPI portion is a valid percentage.

        Extension point: override to relax or tighten the rule.

        :return: True when the KPI portion is between 0 and 100
        """
        self.ensure_one()
        return 0.0 <= self.kpi_portion <= 100.0

    @api.constrains("plan_id", "perspective_id")
    def _check_perspective_required(self):
        """Require a perspective on Balanced Scorecard objectives.

        :raises ValidationError: when the condition method returns False
        """
        for record in self.sudo():
            if not record._check_perspective_required_condition():
                error_message = (
                    _(
                        """
Context: Create or update strategy objective
Database ID: %s
Problem: Balanced Scorecard objectives require a perspective.
Solution: Select a perspective for the objective
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)

    def _check_perspective_required_condition(self):
        """Tell whether the perspective rule is satisfied.

        Extension point: override to relax or tighten the rule.

        :return: False only for a Balanced Scorecard objective without a
            perspective
        """
        self.ensure_one()
        methodology = self.plan_id.type_id.methodology
        return not (methodology == "bsc" and not self.perspective_id)

    @api.constrains("plan_id", "employee_id")
    def _check_employee_cascade_level(self):
        """Reject employees on plans that only cascade to departments.

        :raises ValidationError: when the condition method returns False
        """
        for record in self.sudo():
            if not record._check_employee_cascade_level_condition():
                error_message = (
                    _(
                        """
Context: Create or update strategy objective
Database ID: %s
Problem: This plan type does not allow cascading objectives to employees.
Solution: Remove the employee or use a plan type that cascades to employees
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)

    def _check_employee_cascade_level_condition(self):
        """Tell whether the plan type allows the chosen employee.

        Extension point: override to relax or tighten the rule.

        :return: True when there is no employee or the plan type
            cascades down to employees
        """
        self.ensure_one()
        if not self.employee_id:
            return True
        return self.plan_id.type_id.cascade_level == "employee"

    @api.constrains("department_id", "employee_id")
    def _check_employee_department(self):
        """Reject employees outside the department of the objective.

        :raises ValidationError: when the condition method returns False
        """
        for record in self.sudo():
            if not record._check_employee_department_condition():
                error_message = (
                    _(
                        """
Context: Create or update strategy objective
Database ID: %s
Problem: The employee must belong to the objective department.
Solution: Choose an employee of the objective department
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)

    def _check_employee_department_condition(self):
        """Tell whether the employee belongs to the objective department.

        Extension point: override to relax or tighten the rule.

        :return: True when there is no employee or the employee works
            in the department of the objective
        """
        self.ensure_one()
        if not self.employee_id:
            return True
        return self.employee_id.department_id == self.department_id

    @api.constrains("parent_id")
    def _check_parent_recursion(self):
        """Reject a parent objective hierarchy that contains a cycle.

        :raises ValidationError: when an objective is its own ancestor
        """
        if not self._check_recursion():
            error_message = (
                _(
                    """
Context: Set parent objective
Database ID: %s
Problem: An objective cannot be its own ancestor.
Solution: Choose a parent objective that is not a child of this objective
"""
                )
                % (self.ids,)
            )
            raise ValidationError(error_message)

    @api.constrains("plan_id", "parent_id")
    def _check_parent_plan(self):
        """Reject parent objectives from an unrelated plan.

        :raises ValidationError: when the condition method returns False
        """
        for record in self.sudo():
            if not record._check_parent_plan_condition():
                error_message = (
                    _(
                        """
Context: Set parent objective
Database ID: %s
Problem: The parent objective must belong to the same plan or an ancestor plan.
Solution: Choose a parent objective of the same plan or of a parent plan
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)

    def _check_parent_plan_condition(self):
        """Tell whether the parent objective plan is the plan or above it.

        Extension point: override to relax or tighten the rule.

        :return: True when there is no parent objective or its plan is
            the plan of this objective or one of the ancestor plans
        """
        self.ensure_one()
        if not self.parent_id:
            return True
        allowed_plan = self.plan_id
        while allowed_plan:
            if allowed_plan == self.parent_id.plan_id:
                return True
            allowed_plan = allowed_plan.parent_id
        return False

    @ssi_decorator.pre_open_check()
    def _10_check_plan_open(self):
        """Reject starting an objective before its plan is in progress.

        Runs in the ``pre_open_check`` slot, so the objective stays
        untouched when the check fails.

        :raises UserError: when the plan is not in progress
        """
        self.ensure_one()
        if self.plan_id.state != "open":
            error_message = (
                _(
                    """
Context: Start objective
Database ID: %s
Problem: The plan must be in progress before opening objectives.
Solution: Start the plan before starting this objective
"""
                )
                % (self.id,)
            )
            raise UserError(error_message)

    @ssi_decorator.pre_open_check()
    def _20_check_child_weight(self):
        """Reject starting a parent whose contributing weights are not 100%.

        Cancelled children are excluded from the total. Runs in the
        ``pre_open_check`` slot, after the plan check.

        :raises UserError: when the total weight of the contributing,
            non-cancelled child objectives differs from 100%
        """
        self.ensure_one()
        contributing = self.child_ids.filtered(
            lambda r: r.contribute_to_parent and r.state != "cancel"
        )
        if not contributing:
            return
        total_weight = sum(contributing.mapped("weight"))
        if float_compare(total_weight, 100.0, precision_digits=2) != 0:
            error_message = (
                _(
                    """
Context: Start objective
Database ID: %s
Problem: Total weight of contributing child objectives must be 100%%.
Solution: Change the weights of the child objectives so that they add up to 100%%
"""
                )
                % (self.id,)
            )
            raise UserError(error_message)

    @ssi_decorator.pre_open_check()
    def _30_check_kpi_weight(self):
        """Reject starting an objective whose KPI weights are not 100%.

        Runs in the ``pre_open_check`` slot, after the child weight
        check. Only the KPIs in the scorecard are counted, and an
        objective without KPIs in the scorecard passes.

        :raises UserError: when the total weight of the KPIs in the
            scorecard differs from 100%
        """
        self.ensure_one()
        scorecard_kpis = self._get_scorecard_kpis()
        if not scorecard_kpis:
            return
        total_weight = sum(scorecard_kpis.mapped("weight"))
        if float_compare(total_weight, 100.0, precision_digits=2) != 0:
            error_message = (
                _(
                    """
Context: Start objective
Database ID: %s
Problem: Total KPI weight of an objective must be 100%%.
Solution: Change the weights of the KPIs so that they add up to 100%%
"""
                )
                % (self.id,)
            )
            raise UserError(error_message)

    @ssi_decorator.insert_on_form_view()
    def _insert_form_element(self, view_arch):
        if self._automatically_insert_view_element:
            view_arch = self._reconfigure_statusbar_visible(view_arch)
        return view_arch

    @api.model
    def _get_policy_field(self):
        res = super()._get_policy_field()
        policy_field = [
            "open_ok",
            "done_ok",
            "cancel_ok",
            "restart_ok",
            "manual_number_ok",
        ]
        res += policy_field
        return res

    @api.depends("name", "title")
    def _compute_display_name(self):
        """Recompute the stored display name.

        The depends cover the document number and the title, so the
        stored name follows a title change.
        """
        super()._compute_display_name()

    def name_get(self):
        """Return ``number - title``, or the title for unnumbered records.

        :return: list of ``(id, display name)`` tuples
        :rtype: list
        """
        result = []
        for record in self:
            title = record.title or ""
            if record.name and record.name != "/":
                name = "%s - %s" % (record.name, title) if title else record.name
            else:
                name = title or "*%s" % record.id
            result.append((record.id, name))
        return result

    @api.model
    def _name_search(
        self, name="", args=None, operator="ilike", limit=100, name_get_uid=None
    ):
        """Search by document number or by title.

        :param name: text typed by the user
        :param args: extra domain
        :param operator: comparison operator requested by the caller
        :param limit: maximum number of records
        :param name_get_uid: user used to resolve the names
        :return: ids of the matching records
        """
        args = list(args or [])
        domain = []
        if name:
            connector = "&" if operator in expression.NEGATIVE_TERM_OPERATORS else "|"
            domain = [connector, ("name", operator, name), ("title", operator, name)]
        return self._search(
            expression.AND([domain, args]),
            limit=limit,
            access_rights_uid=name_get_uid,
        )
