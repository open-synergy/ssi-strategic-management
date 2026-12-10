# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
{
    "name": "Strategic Management + Operating Unit",
    "version": "14.0.1.0.2",
    "website": "https://simetri-sinergi.id",
    "author": "OpenSynergy Indonesia, PT. Simetri Sinergi Indonesia",
    "license": "AGPL-3",
    "installable": True,
    "auto_install": False,
    "depends": [
        "ssi_strategic_management",
        "ssi_operating_unit_mixin",
        "web_tour",
    ],
    "data": [
        "security/res_groups/strategy_plan.xml",
        "security/res_groups/strategy_objective.xml",
        "security/res_groups/strategy_review.xml",
        "security/ir_rule/strategy_plan.xml",
        "security/ir_rule/strategy_objective.xml",
        "security/ir_rule/strategy_review.xml",
        "security/ir_rule/strategy_kpi.xml",
        "security/ir_rule/strategy_kpi_target.xml",
        "security/ir_rule/strategy_kpi_measurement.xml",
        "security/ir_rule/strategy_outcome.xml",
        "security/ir_rule/strategy_objective_influence.xml",
        "security/ir_rule/strategy_capability_assessment.xml",
        "security/ir_rule/strategy_review_line.xml",
        "security/ir_rule/strategy_review_action.xml",
        "views/strategy_plan.xml",
        "views/strategy_objective.xml",
        "views/strategy_review.xml",
        "views/assets.xml",
    ],
}
