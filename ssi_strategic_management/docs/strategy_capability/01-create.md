# Create Capability

> **Module:** `ssi_strategic_management`\
> **Model:** `strategy_capability`\
> **Menu:** Strategic Management > Configuration > Capabilities\
> **Actor:** user in group `Strategy Capability`\
> **Inline Actions:** `action_generate_code` (Generate Code)

## Pre-Condition

- **Config:** An active `sequence.template` exists for `strategy_capability` (only
  needed for **Generate Code**).
- **Access:** User is in group `Strategy Capability`.

## Flow

1. Open the **Strategic Management > Configuration > Capabilities** menu.
2. Click the **New** button. **(14.0: "Create")**
3. Fill in the required fields:
   - **Name** _(required)_: Enter the name of the capability (e.g. "Teaching").
   - **Code** _(required)_: Enter a unique code identifying this record (e.g. "CAP01"),
     or enter **/** to assign it later using **Generate Code**.
   - **Description**: Describe what the organization must be able to do.
4. Click **Generate Code** in the header to automatically assign a code from the
   `sequence.template` configured for `strategy_capability`. This requires an active
   `sequence.template` for this model — without one, the action fails with an error. You
   may also leave the Code field as **/** or type a code manually instead.
5. Click **Save**.

## Post-Condition

- A new Capability record is created and active.
- The new Capability becomes selectable on the **Capabilities** tab of objectives and
  initiatives, and on capability assessments.
