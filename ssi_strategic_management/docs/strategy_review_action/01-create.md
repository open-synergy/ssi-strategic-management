# Create Strategy Review Corrective Action

> **Module:** `ssi_strategic_management`\
> **Model:** `strategy_review.action`\
> **Menu:** Strategic Management > Monitoring > Corrective Actions\
> **Actor:** user in group `User` (`strategy_review_user_group`)\
> **State:** `—` → `open`\
> **Requires:** `strategy_review/01-create`

## Pre-Condition

- **Data:** A **Review** exists with a snapshot, so that it has at least one line (see
  `strategy_review/01-create`).
- **Data:** When the action is about a KPI or an initiative, that KPI or initiative
  exists.
- **Access:** User is in group `User` (`strategy_review_user_group`) or the higher
  `Validator` group, which includes it.

## Flow

1. Open the **Strategic Management > Monitoring > Corrective Actions** menu.
2. Click the **New** button. **(14.0: "Create")**
3. Fill in the required fields:
   - **Review Line** _(required)_: Select the snapshot line that the action follows
     from.
   - **Type** _(required)_: Select **Revise Target**, **Revise KPI**, **Revise
     Initiative**, **Stop Initiative**, **New Initiative** or **Other**.
   - **Description** _(required)_: Describe what has to be done.
4. Optionally fill in the other fields:
   - **KPI**: Select the KPI of the action. It is required for the types **Revise
     Target** and **Revise KPI**.
   - **Initiative**: Select the initiative of the action. It is required for the types
     **Revise Initiative** and **Stop Initiative**.
   - **Objective**: Select the objective of the action.
5. Click **Save**.

## Post-Condition

- A new Strategy Review Corrective Action record is created in **Open** state and is
  listed on the **Corrective Actions** list.
- The **Review** column shows the review of the selected line.
- The action is counted in the **Actions** column of its line on the **Snapshot** tab of
  the review, and the **Corrective Actions** button of that line lists it (see
  `strategy_review/16-open-corrective-actions`).
- The action only records the decision. The target, the KPI or the initiative is not
  changed by it.
- After the review is done, open the action and set **State** to **Done** to close it.
