.. image:: https://img.shields.io/badge/licence-AGPL--3-blue.svg
   :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
   :alt: License: AGPL-3

==================================================
Strategic Management + Analytic Budget Integration
==================================================

This module no longer carries any feature. The extension of the strategy
initiative (analytic account, cost category and budget figures) and the cost
summary of the strategy plan have moved to the repository
https://github.com/open-synergy/ssi-portfolio-management, module
``ssi_portfolio_management_analytic_budget``.

This module stays installed only as a container for the upgrade: its
migration script hands the ownership of the columns ``analytic_account_id``
and ``cost_category`` over to ``ssi_portfolio_management_analytic_budget``
without losing data. Install ``ssi_portfolio_management_analytic_budget``
instead, and do not uninstall this module before the upgrade to this
version has finished.


Installation
============

To install this module, you need to:

1.  Clone the branch 14.0 of the repository https://github.com/open-synergy/ssi-strategic-management
2.  Add the path to this repository in your configuration (addons-path)
3.  Update the module list (Must be on developer mode)
4.  Go to menu *Apps -> Apps -> Main Apps*
5.  Search For *Strategic Management + Analytic Budget Integration*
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
