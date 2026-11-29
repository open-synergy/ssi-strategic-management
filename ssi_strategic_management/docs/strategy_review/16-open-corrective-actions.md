# Open Corrective Actions of a Review Line

> **Module:** `ssi_strategic_management`\
> **Model:** `strategy_review`\
> **Menu:** Strategic Management > Monitoring > Reviews\
> **Actor:** user in group `Viewer` (`strategy_review_viewer_group`) to see the actions,
> user in group `User` (`strategy_review_user_group`) to create them\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** The review has a snapshot, so that its **Snapshot** tab lists at least one
  line (see `01-create`). The review can be in any status.
- **Access:** User is in group `Viewer` (`strategy_review_viewer_group`) to open the
  list of actions. Creating an action also needs group `User`
  (`strategy_review_user_group`) or the higher `Validator` group, which includes it.

## Flow

1. Open the **Strategic Management > Monitoring > Reviews** menu.
2. Open the review.
3. Open the **Snapshot** tab. The **Actions** column of each line shows how many
   corrective actions follow from it.
4. On the line, click the **Corrective Actions** button. The list that opens shows only
   the corrective actions of that line.
5. Click the **New** button. **(14.0: "Create")**
6. Fill in the required fields. The **Review Line** is already filled in with the line,
   and so are the **Objective**, the **KPI** and the **Initiative** of the line:
   - **Type** _(required)_: Select **Revise Target**, **Revise KPI**, **Revise
     Initiative**, **Stop Initiative**, **New Initiative** or **Other**.
   - **Description** _(required)_: Describe what has to be done.
7. Click **Save**.
8. Click the name of the review in the breadcrumb to go back to the review.

## Post-Condition

- A new Strategy Review Corrective Action record is created in **Open** state, tied to
  the line that the button was clicked on.
- Back on the **Snapshot** tab, the **Actions** column of that line counts the new
  action.
- Opening the list does not change the review or its line: the button can be used in
  every status of the review.
- Typing the **Comment** and the **Corrective Action** text on the line works as before
  and is not affected by this button.
