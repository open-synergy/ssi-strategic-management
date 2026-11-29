.. image:: https://img.shields.io/badge/licence-AGPL--3-blue.svg
   :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
   :alt: License: AGPL-3

====================
Strategic Management
====================

Strategic management application for companies that run on Odoo: strategic
plans, Balanced Scorecard perspectives, OKR, KPI measures and initiatives.
This module provides the application skeleton, the security categories, the
main menu and the master data shared by the whole module family:
perspectives, the measure library, score categories and plan types. It
also provides the strategy plan, the parent document of every objective,
KPI and initiative, which can be nested into sub-plans and goes through
an approval workflow. Strategy objectives belong to a plan and are cascaded
to departments and, when the plan type allows it, to employees, from a
parent objective down to its children. Each objective is measured by KPIs
(including OKR key results) that have targets per period and
measurements, and every target and KPI is scored according to the score
method of the KPI. Between an objective and its KPIs sits the outcome
layer: an objective is broken down into short term or sustained outcomes,
a KPI can be tied to an outcome of its objective and is marked as an output
or an outcome KPI. Measures of the library have a class (strategic outcome,
process quality, readiness or guardrail) and a state (draft, on hold or
active), and only the KPIs that are in the scorecard, with an active
measure, count in the score of the objective and of the plan. The
objective tree shows the objectives with their outcomes and KPIs. Measurements are recorded manually or computed
automatically: by an aggregate over Odoo data configured without code (with
an optional ratio), by Python code, or by rolling up child KPIs. They can be
computed on demand with the Compute button or on a schedule, and an
automatic value can be overridden by a manual one with a dissenting note.
Strategic initiatives are the units of work of the portfolio: a service, process,
event, program, project or experiment. They belong to a plan, run in the run or
improve mode (filled from the work type and open to override), may carry a
portfolio decision (keep, improve, merge, defer or stop) with a note, and chain
their input, activity, output, practice change, outcomes and North Star
contribution in a seven stage logic model that can point to KPIs and outcomes.
They are linked to the objectives and KPIs
they are meant to move, and go through an approval workflow that can end in
completion, cancellation or termination. The progress of an initiative is
entered manually, derived from its weighted milestones, or computed by
Python code, and its health (on track, at risk or off track) compares the
progress with the elapsed share of the period, using thresholds configured
on the plan type. The health is recalculated every day, and other modules
can add their own sources of gap.
Strategy reviews are periodic reviews of a plan, optionally for one department
only: a snapshot copies the scores of the objectives, the targets, realizations
and scores of the KPIs, the progress and health of the initiatives and the
score of the plan, reviewers add comments and corrective actions, and the
review goes through an approval workflow. Finishing a review locks the
measurements recorded inside its period, and cancelling it unlocks them again.
Capabilities of the organization are kept as master data, linked both ways to
the objectives and initiatives that rely on them or build them, and assessed
per plan on a 0 to 4 proof rubric with evidence and an evidence level.


Work Instruction
================

Perspective
-----------

* `Create Perspective <docs/strategy_perspective/01-create.html>`_

Measure
-------

* `Create Measure <docs/strategy_measure/01-create.html>`_

Outcome
-------

* `Create Strategy Outcome <docs/strategy_outcome/01-create.html>`_

Score Category
--------------

* `Create Score Category <docs/strategy_score_category/01-create.html>`_

Plan Type
---------

* `Create Plan Type <docs/strategy_plan_type/01-create.html>`_

Evidence Level
--------------

* `Create Evidence Level <docs/strategy_evidence_level/01-create.html>`_

Capability
----------

* `Create Capability <docs/strategy_capability/01-create.html>`_

Capability Assessment
---------------------

* `Create Capability Assessment <docs/strategy_capability_assessment/01-create.html>`_

Plan
----

* `Create Plan <docs/strategy_plan/01-create.html>`_
* `Confirm Plan <docs/strategy_plan/04-confirm.html>`_
* `Approve Plan <docs/strategy_plan/05-approve.html>`_
* `Reject Plan <docs/strategy_plan/06-reject.html>`_
* `Start Plan <docs/strategy_plan/07-start.html>`_
* `Finish Plan <docs/strategy_plan/09-finish.html>`_
* `Cancel Plan <docs/strategy_plan/10-cancel.html>`_
* `Restart Plan <docs/strategy_plan/12-restart.html>`_
* `Reset Plan Document Number <docs/strategy_plan/13-reset-number.html>`_
* `Restart Plan Approval Process <docs/strategy_plan/14-restart-approval.html>`_
* `Reload Plan Policy Template <docs/strategy_plan/15-reload-policy-template.html>`_

Objective
---------

* `Create Objective <docs/strategy_objective/01-create.html>`_
* `Edit Objective <docs/strategy_objective/02-edit.html>`_
* `Start Objective <docs/strategy_objective/07-start.html>`_
* `Finish Objective <docs/strategy_objective/09-finish.html>`_
* `Cancel Objective <docs/strategy_objective/10-cancel.html>`_
* `Restart Objective <docs/strategy_objective/12-restart.html>`_
* `Reset Objective Document Number <docs/strategy_objective/13-reset-number.html>`_
* `Reload Objective Policy Template <docs/strategy_objective/15-reload-policy-template.html>`_
* `Browse Objective Tree <docs/strategy_objective/16-browse-objective-tree.html>`_

Initiative
----------

* `Create Initiative <docs/strategy_initiative/01-create.html>`_
* `Edit Initiative <docs/strategy_initiative/02-edit.html>`_
* `Confirm Initiative <docs/strategy_initiative/04-confirm.html>`_
* `Approve Initiative <docs/strategy_initiative/05-approve.html>`_
* `Reject Initiative <docs/strategy_initiative/06-reject.html>`_
* `Start Initiative <docs/strategy_initiative/07-start.html>`_
* `Finish Initiative <docs/strategy_initiative/09-finish.html>`_
* `Cancel Initiative <docs/strategy_initiative/10-cancel.html>`_
* `Terminate Initiative <docs/strategy_initiative/11-terminate.html>`_
* `Restart Initiative <docs/strategy_initiative/12-restart.html>`_
* `Reset Initiative Document Number <docs/strategy_initiative/13-reset-number.html>`_
* `Restart Initiative Approval Process <docs/strategy_initiative/14-restart-approval.html>`_
* `Reload Initiative Policy Template <docs/strategy_initiative/15-reload-policy-template.html>`_

Review
------

* `Create Review <docs/strategy_review/01-create.html>`_
* `Confirm Review <docs/strategy_review/04-confirm.html>`_
* `Approve Review <docs/strategy_review/05-approve.html>`_
* `Reject Review <docs/strategy_review/06-reject.html>`_
* `Finish Review <docs/strategy_review/09-finish.html>`_
* `Cancel Review <docs/strategy_review/10-cancel.html>`_
* `Restart Review <docs/strategy_review/12-restart.html>`_
* `Reset Review Document Number <docs/strategy_review/13-reset-number.html>`_
* `Restart Review Approval Process <docs/strategy_review/14-restart-approval.html>`_
* `Reload Review Policy Template <docs/strategy_review/15-reload-policy-template.html>`_
* `Open Corrective Actions of a Review Line <docs/strategy_review/16-open-corrective-actions.html>`_


Installation
============

To install this module, you need to:

1.  Clone the branch 14.0 of the repository https://github.com/open-synergy/ssi-strategic-management
2.  Add the path to this repository in your configuration (addons-path)
3.  Update the module list (Must be on developer mode)
4.  Go to menu *Apps -> Apps -> Main Apps*
5.  Search For *Strategic Management*
6.  Install the module


Bug Tracker
===========

Bugs are tracked on `GitHub Issues
<https://github.com/open-synergy/ssi-strategic-management/issues>`_. In case of trouble, please
check there if your issue has already been reported. If you spotted it first,
help us smash it by providing detailed and welcomed feedback.


Credits
=======

Contributors
------------

* Andhitia Rama <andhitia.r@gmail.com>
* Michael Viriyananda <viriyananda.michael@gmail.com>

Maintainer
----------

.. image:: https://simetri-sinergi.id/logo.png
   :alt: PT. Simetri Sinergi Indonesia
   :target: https://simetri-sinergi.id

This module is maintained by the PT. Simetri Sinergi Indonesia.
