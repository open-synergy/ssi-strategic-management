# Browse Objective Tree

> **Module:** `ssi_strategic_management`\
> **Model:** `strategy_objective`\
> **Menu:** Strategic Management > Reporting > Objective Tree\
> **Actor:** user in group `Viewer` (`strategy_objective_viewer_group`)

## Pre-Condition

- **Data:** At least one **Strategy Objective** exists. To see the lower levels, the
  objective has an **Outcome** (see `strategy_outcome`) and a **KPI** tied to that
  outcome, or a **KPI** that is not tied to any outcome.
- **Access:** User is in group `Viewer` (`strategy_objective_viewer_group`) or a higher
  group that includes it.

## Flow

1. Open the **Strategic Management > Reporting > Objective Tree** menu. The tree lists
   the root objectives with their department, perspective, score and status.
2. Click the expand icon in front of an objective to open its levels. The objective
   shows, in this order, its child objectives, its outcomes and its **KPIs without
   Outcome**.
3. Click the expand icon in front of an outcome. The outcome shows the KPIs that are
   tied to it, with their measure, result level and score.
4. Click a KPI row. The form of the KPI opens.

## Post-Condition

- The tree shows each objective with its outcomes and, under each outcome, its KPIs.
  KPIs that are not tied to an outcome are shown directly under the objective.
- The **Score** column of a KPI row shows the score of the KPI.
- The form of the clicked KPI is displayed. No record is changed.
