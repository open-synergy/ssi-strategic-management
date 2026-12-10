# Create Strategy Plan

> **Module:** `ssi_strategic_management_operating_unit`\
> **Extends:** ssi_strategic_management — model `strategy_plan`, action `01-create`

## Additional Pre-Condition

- **Module:** `ssi_strategic_management_operating_unit` is installed.

## Additional Fields

When this module is installed, the create form gains one field, visible only when the
_Multiple Operating Unit_ feature is available to the user (group **Multiple Operating
Unit**):

- **Operating Unit**: Automatically filled with the default operating unit of the acting
  user. Change if needed. A sub-plan can belong to another operating unit than its
  parent plan, because the parent plan is the head office plan and its sub-plans are the
  plans of the operating units.

The **Operating Unit** column can be shown in the plan list, and the list can be grouped
by **Operating Unit**.

## Modified — Record Visibility

- The plan list is now filtered by operating unit (record rules): a user in the group
  **Operating Unit** (`strategy_plan_ou_group`) only sees the plans of the operating
  units the user is assigned to, **and** the parent plan of such a plan, read-only. The
  user cannot change the parent plan. The capability assessments of a plan are scoped
  the same way, through the operating unit of their plan. This is not a Flow step.
