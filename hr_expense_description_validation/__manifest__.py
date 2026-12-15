# Copyright 2024 Systango Technologies
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl-3.0)

{
    "name": "HR Expense Description Validation",
    "summary": "Validate minimum description length on expense submission",
    "version": "18.0.1.0.0",
    "development_status": "Alpha",
    "category": "Human Resources/Expenses",
    "website": "https://github.com/SystangoTechnologies/odoo-hr-expense",
    "author": "Systango Technologies, Odoo Community Association (OCA)",
    "license": "AGPL-3",
    "application": False,
    "installable": True,
    "depends": [
        "hr_expense",
    ],
    "data": [
        "views/res_config_settings_views.xml",
    ],
}
