# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
{
    "name": "Strategic Management + Analytic Budget Integration",
    "version": "14.0.1.1.0",
    "website": "https://simetri-sinergi.id",
    "author": "OpenSynergy Indonesia, PT. Simetri Sinergi Indonesia",
    "license": "AGPL-3",
    "installable": True,
    "depends": [
        "ssi_strategic_management",
        "ssi_analytic_budget",
        "web_tour",
    ],
    "data": [
        "views/strategy_initiative.xml",
        "views/strategy_plan.xml",
        "views/analytic_budget_budget.xml",
        "views/assets.xml",
    ],
}
