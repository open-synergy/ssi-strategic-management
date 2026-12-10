# Create Strategy Objective

> **Module:** `ssi_strategic_management_operating_unit`\
> **Extends:** ssi_strategic_management — model `strategy_objective`, action `01-create`

## Additional Pre-Condition

- **Module:** `ssi_strategic_management_operating_unit` is installed.

## Additional Fields

When this module is installed, the create form gains one field, visible only when the
_Multiple Operating Unit_ feature is available to the user (group **Multiple Operating
Unit**):

- **Operating Unit**: Automatically filled with the operating unit of the selected
  **Plan**, not with the default operating unit of the acting user. It is filled again
  every time another **Plan** is selected. The operating unit of the objective must be
  the operating unit of its plan.

The **Operating Unit** column can be shown in the objective list, and the list can be
grouped by **Operating Unit**.

## Modified Validation

- Saving the objective fails **when** both the objective and its plan have an operating
  unit and the two are different. Select the operating unit of the plan, or change the
  plan of the objective.
- An objective without an operating unit, or an objective of a plan without an operating
  unit, is not checked.

## Modified — Record Visibility

- The objective list is now filtered by operating unit (record rules): a user in the
  group **Operating Unit** (`strategy_objective_ou_group`) only sees the objectives of
  the operating units the user is assigned to, **and** the objectives of the parent plan
  of the plans of those units, read-only, so that an objective can be linked to a head
  office objective. The KPIs, the KPI targets, the measurements, the outcomes and the
  influences of an objective are scoped through the operating unit of their objective.
  This is not a Flow step.
