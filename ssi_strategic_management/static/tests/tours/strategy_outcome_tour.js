// Copyright 2026 OpenSynergy Indonesia
// Copyright 2026 PT. Simetri Sinergi Indonesia
// License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

odoo.define("ssi_strategic_management.strategy_outcome_tour", function (require) {
    "use strict";

    var tour = require("web_tour.tour");

    // IK: docs/strategy_outcome/01-create.md
    tour.register(
        "ssi_strategic_management_strategy_outcome_create",
        {
            test: true,
            url: "/web",
        },
        [
            // ── Flow 1 — Open the Strategic Management > Strategy >
            // Outcomes menu.
            tour.stepUtils.showAppsMenuItem(),
            {
                content: "Open the Strategic Management app",
                trigger:
                    '.o_app[data-menu-xmlid="ssi_strategic_management.menu_strategic_management_root"]',
            },
            {
                content: "Open the Strategy menu",
                trigger:
                    '.o_menu_sections [data-menu-xmlid="ssi_strategic_management.menu_strategic_management_strategy"]',
            },
            {
                content: "Open the Outcomes menu",
                trigger:
                    '.o_menu_sections [data-menu-xmlid="ssi_strategic_management.strategy_outcome_menu"]',
            },
            {
                // Gate: wait until the TARGET action is mounted, not just
                // "a list is on screen".
                content: "Outcomes list is displayed",
                trigger: ".o_control_panel .breadcrumb-item.active:contains(Outcomes)",
                extra_trigger: ".o_list_view",
                run: function () {
                    // Assertion only; do not trigger the default click action.
                },
            },

            // ── Flow 2 — Click the New button. (14.0: "Create")
            {
                content: "Click New",
                trigger: ".o_list_button_add",
                extra_trigger: ".o_list_view",
            },
            {
                content: "Form is open in edit mode",
                trigger: ".o_form_view.o_form_editable",
                run: function () {
                    // Assertion only; do not trigger the default click action.
                },
            },

            // ── Flow 3 — Fill in the required fields: Name, Objective.
            // Term keeps its default value.
            {
                content: "Fill in the Name",
                trigger: ".o_field_widget[name='name']",
                extra_trigger: ".o_form_view.o_form_editable",
                run: "text TOUR Outcome Create",
            },
            {
                content: "Type the Objective",
                trigger: ".o_field_many2one[name='objective_id'] input",
                extra_trigger: ".o_form_view.o_form_editable",
                run: "text Tour Outcome Objective",
            },
            {
                content: "Pick the Objective from the dropdown",
                trigger:
                    ".ui-autocomplete .ui-menu-item a:contains(Tour Outcome Objective)",
                in_modal: false,
            },

            // ── Flow 4 (Sequence and the Description tab) is explicitly
            // optional and is skipped.

            // ── Flow 5 — Click Save.
            {
                content: "Save the record",
                trigger: ".o_form_button_save",
            },

            // ── Post-Condition — a new Strategy Outcome record is created.
            {
                content: "Record is saved",
                trigger:
                    ".o_control_panel .breadcrumb-item.active:contains(TOUR Outcome Create)",
                extra_trigger: ".o_form_view.o_form_readonly",
                run: function () {
                    // Assertion only; do not trigger the default click action.
                },
            },
        ]
    );
});
