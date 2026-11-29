# Create Strategy Outcome

> **Module:** `ssi_strategic_management`\
> **Model:** `strategy_outcome`\
> **Menu:** Strategic Management > Strategy > Outcomes\
> **Actor:** user in group `User` (`strategy_objective_user_group`)

## Pre-Condition

- **Data:** A **Strategy Objective** exists (see `strategy_objective`). The outcome is
  always created under one objective.
- **Access:** User is in group `User` (`strategy_objective_user_group`) or the higher
  `Validator` group, which includes it.

## Flow

1. Open the **Strategic Management > Strategy > Outcomes** menu.
2. Click the **New** button. **(14.0: "Create")**
3. Fill in the required fields:
   - **Name** _(required)_: Enter the name of the outcome (e.g. "Students pass the
     national exam").
   - **Objective** _(required)_: Select the strategy objective that the outcome belongs
     to.
   - **Term** _(required)_: Automatically defaulted to **Short Term**. Select
     **Sustained** for an outcome that has to be kept over time.
4. Optionally fill in the other fields:
   - **Sequence**: Automatically defaulted to **10**. Change it to control the order of
     the outcome among the outcomes of its objective.
   - On the **Description** tab, type the description of the outcome.
5. Click **Save**.

## Post-Condition

- A new Strategy Outcome record is created and listed under the selected objective.
- The **Plan** field shows the plan of the selected objective.
- The outcome is listed on the **Outcomes** tab of its objective and is available in the
  **Outcome** field of the KPIs of that objective.
