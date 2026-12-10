.. image:: https://img.shields.io/badge/licence-AGPL--3-blue.svg
   :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
   :alt: License: AGPL-3

===========================================
Strategic Management + Operating Unit
===========================================

Glue module between ``ssi_strategic_management`` and the operating unit
mixin. A strategy plan, a strategy objective and a strategy review each belong
to one operating unit. The operating unit of a plan defaults to the one of the
user, and an objective or a review takes the operating unit of its plan: when
it is created and when another plan is selected on its form. When both an
objective or a review and its plan have an operating unit, the two must be the
same. A sub-plan can belong to another operating unit than its parent plan,
because the parent plan is the head office plan and its sub-plans are the plans
of the operating units.

Each model gets a data ownership group, *Operating Unit*, with a record rule:
a user of the group only sees the plans, the objectives and the reviews of the
operating units the user is assigned to. The user can also read, but not
change, the parent plan of those plans and the objectives of that parent plan,
so that an objective of a unit can be linked to an objective of the head office
plan. The KPIs, the KPI targets, the measurements, the outcomes, the
influences between objectives, the capability assessments, and the lines and
corrective actions of a review have no operating unit of their own; they are
scoped through the operating unit of their objective, plan or review. The
*Company* group of the base module implies the *Operating Unit* group, so the
wider scopes keep their view.

The module does not fill the operating unit of the data that existed before it
was installed, and it does not change the lifecycle of the plan, the objective
or the review, which stay with ``ssi_strategic_management``.


Work Instruction
================

* `Create Strategy Plan <docs/strategy_plan/01-create.html>`_
* `Create Strategy Objective <docs/strategy_objective/01-create.html>`_
* `Create Strategy Review <docs/strategy_review/01-create.html>`_


Installation
============

To install this module, you need to:

1.  Clone the branch 14.0 of the repository https://github.com/open-synergy/ssi-strategic-management
2.  Add the path to this repository in your configuration (addons-path)
3.  Update the module list (Must be on developer mode)
4.  Go to menu *Apps -> Apps -> Main Apps*
5.  Search For *Strategic Management + Operating Unit*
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

Maintainer
----------

.. image:: https://simetri-sinergi.id/logo.png
   :alt: PT. Simetri Sinergi Indonesia
   :target: https://simetri-sinergi.id

This module is maintained by the PT. Simetri Sinergi Indonesia.
