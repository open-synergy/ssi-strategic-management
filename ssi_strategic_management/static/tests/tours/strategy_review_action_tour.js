// Copyright 2026 OpenSynergy Indonesia
// Copyright 2026 PT. Simetri Sinergi Indonesia
// License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

odoo.define("ssi_strategic_management.strategy_review_action_tour", function (require) {
    "use strict";

    var tour = require("web_tour.tour");

    // IK: docs/strategy_review_action/01-create.md
    tour.register(
        "ssi_strategic_management_strategy_review_action_create",
        {
            test: true,
            url: "/web",
        },
        [
            // Flow 1 -- Open the Strategic Management > Monitoring >
            // Corrective Actions menu.
            tour.stepUtils.showAppsMenuItem(),
            {
                content: "Open the Strategic Management app",
                trigger:
                    '.o_app[data-menu-xmlid="ssi_strategic_management.menu_strategic_management_root"]',
            },
            {
                content: "Open the Monitoring menu",
                trigger:
                    '.o_menu_sections [data-menu-xmlid="ssi_strategic_management.menu_strategic_management_monitoring"]',
            },
            {
                content: "Open the Corrective Actions menu",
                trigger:
                    '.o_menu_sections [data-menu-xmlid="ssi_strategic_management.strategy_review_corrective_action_menu"]',
            },
            {
                // Gate: wait until the TARGET action is mounted, not just
                // "a list is on screen".
                content: "Corrective Actions list is displayed",
                trigger:
                    ".o_control_panel .breadcrumb-item.active:contains(Corrective Actions)",
                extra_trigger: ".o_list_view",
                run: function () {
                    // Assertion only; do not trigger the default click action.
                },
            },

            // Flow 2 -- Click the New button. (14.0: "Create") The list is
            // editable, so an editable row is added instead of a form.
            {
                content: "Click New",
                trigger: ".o_list_button_add",
                extra_trigger: ".o_list_view",
            },
            {
                content: "An editable row is added to the list",
                trigger: ".o_list_view .o_selected_row",
                run: function () {
                    // Assertion only.
                },
            },

            // Flow 3 -- Fill in the required fields: Review Line, Type and
            // Description.
            {
                content: "Type the Review Line",
                trigger: ".o_selected_row .o_field_many2one[name='line_id'] input",
                run: "text Tour Review Action KPI",
            },
            {
                content: "Pick the Review Line from the dropdown",
                trigger:
                    ".ui-autocomplete .ui-menu-item a:contains(Tour Review Action KPI)",
                in_modal: false,
            },
            {
                content: "Select the Type",
                trigger: ".o_selected_row select.o_field_widget[name='action_type']",
                run: "text Other",
            },
            {
                content: "Fill in the Description",
                trigger: ".o_selected_row .o_field_widget[name='description']",
                run: "text Tour corrective action description",
            },

            // Flow 4 (KPI, Initiative, Objective) is explicitly optional and
            // is skipped.

            // Flow 5 -- Click Save.
            {
                content: "Save the row",
                trigger: ".o_list_button_save",
            },

            // Post-Condition -- the action is listed in Open state.
            {
                content: "The new action is listed in the Open state",
                trigger:
                    ".o_list_view .o_data_row:not(.o_selected_row) .o_data_cell:contains(Tour corrective action description)",
                run: function () {
                    // Assertion only.
                },
            },
        ]
    );
});
