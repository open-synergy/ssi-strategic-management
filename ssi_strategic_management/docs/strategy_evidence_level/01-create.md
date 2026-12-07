# Create Evidence Level

> **Module:** `ssi_strategic_management`\
> **Model:** `strategy_evidence_level`\
> **Menu:** Strategic Management > Configuration > Evidence Levels\
> **Actor:** user in group `Strategy Evidence Level`\
> **Inline Actions:** `action_generate_code` (Generate Code)

## Pre-Condition

- **Config:** An active `sequence.template` exists for `strategy_evidence_level` (only
  needed for **Generate Code**).
- **Access:** User is in group `Strategy Evidence Level`.

## Flow

1. Open the **Strategic Management > Configuration > Evidence Levels** menu.
2. Click the **New** button. **(14.0: "Create")**
3. Fill in the required fields:
   - **Name** _(required)_: Enter the name of the evidence level (e.g. "Self Declared").
   - **Code** _(required)_: Enter a unique code identifying this record (e.g. "E1"), or
     enter **/** to assign it later using **Generate Code**.
   - **Sequence**: Automatically defaulted to **10**. Change it to control the order of
     the level — lower values are weaker evidence and appear first.
4. Click **Generate Code** in the header to automatically assign a code from the
   `sequence.template` configured for `strategy_evidence_level`. This requires an active
   `sequence.template` for this model — without one, the action fails with an error. You
   may also leave the Code field as **/** or type a code manually instead.
5. Click **Save**.

## Post-Condition

- A new Evidence Level record is created and active.
- The new Evidence Level becomes selectable on KPI measurements and capability
  assessments.
