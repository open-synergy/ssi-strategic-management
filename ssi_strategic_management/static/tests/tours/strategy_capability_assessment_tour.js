// Copyright 2026 OpenSynergy Indonesia
// Copyright 2026 PT. Simetri Sinergi Indonesia
// License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

odoo.define("ssi_strategic_management.strategy_capability_assessment_tour", function (
    require
) {
    "use strict";

    var tour = require("web_tour.tour");

    // IK: docs/strategy_capability_assessment/01-create.md
    tour.register(
        "ssi_strategic_management_strategy_capability_assessment_create",
        {
            test: true,
            url: "/web",
        },
        [
            // ── Flow 1 — Open the Strategic Management > Monitoring >
            // Capability Assessments menu.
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
                content: "Open the Capability Assessments menu",
                trigger:
                    '.o_menu_sections [data-menu-xmlid="ssi_strategic_management.strategy_capability_assessment_menu"]',
            },
            {
                // Gate: wait until the TARGET action is mounted, not just
                // "a list is on screen".
                content: "Capability Assessments list is displayed",
                trigger:
                    ".o_control_panel .breadcrumb-item.active:contains(Capability Assessments)",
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

            // ── Flow 3 — Fill in the required fields: Capability, Plan,
            // Level. Date keeps its default value.
            {
                content: "Type the Capability",
                trigger: ".o_field_many2one[name='capability_id'] input",
                extra_trigger: ".o_form_view.o_form_editable",
                run: "text Tour Assessment Capability",
            },
            {
                content: "Pick the Capability from the dropdown",
                trigger:
                    ".ui-autocomplete .ui-menu-item a:contains(Tour Assessment Capability)",
                in_modal: false,
            },
            {
                content: "Type the Plan",
                trigger: ".o_field_many2one[name='plan_id'] input",
                extra_trigger: ".o_form_view.o_form_editable",
                run: "text Tour Assessment Plan",
            },
            {
                content: "Pick the Plan from the dropdown",
                trigger:
                    ".ui-autocomplete .ui-menu-item a:contains(Tour Assessment Plan)",
                in_modal: false,
            },
            {
                content: "Select the Level",
                trigger: "select.o_field_widget[name='level']",
                extra_trigger: ".o_form_view.o_form_editable",
                run: "text 3 - Consistent",
            },

            // ── Flow 4 — Click Save.
            {
                content: "Save the record",
                trigger: ".o_form_button_save",
            },

            // ── Post-Condition — a new Capability Assessment record is
            // created for the capability, plan and date.
            {
                content: "Record is saved",
                trigger: ".o_form_view.o_form_readonly",
                run: function () {
                    // Assertion only; do not trigger the default click action.
                },
            },
        ]
    );
});
