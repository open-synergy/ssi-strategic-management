# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import models


class StrategyPlan(models.Model):
    _name = "strategy_plan"
    _inherit = [
        "strategy_plan",
        "mixin.single_operating_unit",
    ]

    # Extension of the strategy plan with a single operating unit. The
    # operating unit defaults to the one of the user, and the record rules
    # of this module restrict the users of the operating unit group to
    # the plans of their own operating units. A sub-plan keeps a free
    # operating unit on purpose: the parent plan is the head office plan
    # and its sub-plans are the plans of the units, so there is no
    # constraint towards the parent plan. The objectives and the reviews
    # take the operating unit of the plan in ``strategy_objective`` and
    # ``strategy_review``.
