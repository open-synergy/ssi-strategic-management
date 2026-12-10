// Copyright 2026 OpenSynergy Indonesia
// Copyright 2026 PT. Simetri Sinergi Indonesia
// License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

odoo.define(
    "ssi_strategic_management_operating_unit.strategy_objective_tour",
    function (require) {
        "use strict";

        var tour = require("web_tour.tour");

        // IK: docs/strategy_objective/01-create.md
        //
        // Delta tour: the navigation is the one of the base work instruction
        // (docs/strategy_objective/01-create.md of ssi_strategic_management), and the
        // only assertion is the field this module adds to the form.
        tour.register(
            "ssi_strategic_management_operating_unit_strategy_objective_create",
            {
                test: true,
                url: "/web",
            },
            [
                // -- Flow 1 (base IK) -- Open the Strategic Management > Strategy > Objectives menu.
                tour.stepUtils.showAppsMenuItem(),
                {
                    content: "Open the Strategic Management app",
                    trigger:
                        '.o_app[data-menu-xmlid="ssi_strategic_management.menu_strategic_management_root"]',
                },
                {
                    content: "Open the section menu",
                    trigger:
                        '.o_menu_sections [data-menu-xmlid="ssi_strategic_management.menu_strategic_management_strategy"]',
                },
                {
                    content: "Open the list menu",
                    trigger:
                        '.o_menu_sections [data-menu-xmlid="ssi_strategic_management.strategy_objective_menu"]',
                },
                {
                    // Gate: wait until the TARGET action is mounted, not just
                    // "a list is on screen".
                    content: "The list is displayed",
                    trigger:
                        ".o_control_panel .breadcrumb-item.active:contains(Objectives)",
                    extra_trigger: ".o_list_view",
                    run: function () {
                        // Assertion only; do not trigger the default click.
                    },
                },

                // -- Flow 2 (base IK) -- Click the New button. (14.0: "Create")
                {
                    content: "Click New",
                    trigger: ".o_list_button_add",
                    extra_trigger: ".o_list_view",
                },
                {
                    content: "Form is open in edit mode",
                    trigger: ".o_form_view.o_form_editable",
                    run: function () {
                        // Assertion only.
                    },
                },

                // -- Delta -- the Operating Unit field is on the form. The
                // administrator belongs to the Multiple Operating Unit group,
                // which is the group that shows the field.
                {
                    content: "The Operating Unit field is displayed",
                    trigger: ".o_form_view .o_field_widget[name='operating_unit_id']",
                    extra_trigger: ".o_form_view.o_form_editable",
                    run: function () {
                        // Assertion only; do not trigger the default click.
                    },
                },
            ]
        );
    }
);
