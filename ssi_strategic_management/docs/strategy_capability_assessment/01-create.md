# Create Capability Assessment

> **Module:** `ssi_strategic_management`\
> **Model:** `strategy_capability.assessment`\
> **Menu:** Strategic Management > Monitoring > Capability Assessments\
> **Actor:** user in group `User` (`strategy_plan_user_group`)

## Pre-Condition

- **Data:** At least one **Capability** exists (see `strategy_capability`).
- **Data:** At least one **Plan** exists (see `strategy_plan`).
- **Access:** User is in group `User` (`strategy_plan_user_group`) or the higher
  `Validator` group, which includes it.

## Flow

1. Open the **Strategic Management > Monitoring > Capability Assessments** menu.
2. Click the **New** button. **(14.0: "Create")**
3. Fill in the required fields:
   - **Capability** _(required)_: Select the capability that is assessed.
   - **Plan** _(required)_: Select the plan that the assessment belongs to.
   - **Date** _(required)_: Automatically defaulted to today. Change it to the date of
     the assessment.
   - **Level** _(required)_: Select the level of proof, from **0 - Mandated** to **4 -
     Beneficial and Sustained**.
   - **Evidence**: Describe the evidence that backs the level.
   - **Evidence Level**: Select the level of the evidence.
4. Click **Save**.

## Post-Condition

- A new Capability Assessment record is created for the capability, plan and date.
- The assessment appears on the **Assessments** tab of the capability.
- A second assessment with the same capability, plan and date is rejected.
