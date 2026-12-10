# Create Strategy Review

> **Module:** `ssi_strategic_management_operating_unit`\
> **Extends:** ssi_strategic_management — model `strategy_review`, action `01-create`

## Additional Pre-Condition

- **Module:** `ssi_strategic_management_operating_unit` is installed.

## Additional Fields

When this module is installed, the create form gains one field, visible only when the
_Multiple Operating Unit_ feature is available to the user (group **Multiple Operating
Unit**):

- **Operating Unit**: Automatically filled with the operating unit of the selected
  **Plan**, not with the default operating unit of the acting user. It is filled again
  every time another **Plan** is selected. The operating unit of the review must be the
  operating unit of its plan.

The **Operating Unit** column can be shown in the review list, and the list can be
grouped by **Operating Unit**.

## Modified Validation

- Saving the review fails **when** both the review and its plan have an operating unit
  and the two are different. Select the operating unit of the plan, or change the plan
  of the review.
- A review without an operating unit, or a review of a plan without an operating unit,
  is not checked.

## Modified — Record Visibility

- The review list is now filtered by operating unit (record rules): a user in the group
  **Operating Unit** (`strategy_review_ou_group`) only sees the reviews of the operating
  units the user is assigned to. The lines and the corrective actions of a review are
  scoped through the operating unit of their review. This is not a Flow step.
