.. image:: https://odoo-community.org/readme-banner-image
   :target: https://odoo-community.org/get-involved?utm_source=readme
   :alt: Odoo Community Association

===================================
HR Expense Description Validation
===================================

.. |badge1| image:: https://img.shields.io/badge/maturity-Alpha-red.png
    :target: https://odoo-community.org/page/development-status
    :alt: Alpha
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. |badge3| image:: https://img.shields.io/badge/github-SystangoTechnologies%2Fodoo--hr--expense-lightgray.png?logo=github
    :target: https://github.com/SystangoTechnologies/odoo-hr-expense/tree/18.0/hr_expense_description_validation
    :alt: SystangoTechnologies/odoo-hr-expense

|badge1| |badge2| |badge3|

This module adds validation for minimum description length on expense submissions.
It encourages employees to provide meaningful descriptions when submitting expense reports.

When configured with a minimum length (default 15 characters), expense submissions with
descriptions shorter than the minimum will be blocked with a clear error message listing
all expenses that need better descriptions. Leading and trailing whitespace is excluded
from the character count.

Setting the minimum to 0 disables the validation entirely.

**Table of contents**

.. contents::
   :local:

Configuration
=============

To configure this module, you need to:

1. Go to Expenses > Configuration > Settings
2. Set the "Minimum Description Length" field to the desired number of characters
3. Save the settings

Setting the value to 0 disables the validation.

Usage
=====

To use this module, you need to:

1. Configure the minimum description length in Settings
2. Create an expense with a short description (e.g., "Food")
3. Try to submit the expense report - you will see an error message
4. Update the description to meet the minimum length (e.g., "Team lunch meeting with client")
5. Submit the expense report - it will succeed

Bug Tracker
===========

Bugs are tracked on `GitHub Issues <https://github.com/SystangoTechnologies/odoo-hr-expense/issues>`_.
In case of trouble, please check there if your issue has already been reported.
If you spotted it first, help us to smash it by providing a detailed and welcomed
feedback.

Do not contact contributors directly about support or help with technical issues.

Credits
=======

Authors
-------

* Systango Technologies

Contributors
------------

- Systango Technologies (https://www.systango.com)

Maintainers
-----------

This module is maintained by Systango Technologies.

You are welcome to contribute. To learn how please visit https://odoo-community.org/page/Contribute.
