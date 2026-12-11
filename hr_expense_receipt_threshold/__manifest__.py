# Copyright 2024 Odoo Community Association (OCA)
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

{
    "name": "Expense Receipt Threshold",
    "summary": "Receipt threshold per expense product",
    "version": "18.0.1.0.0",
    "category": "Human Resources",
    "author": "Odoo Community Association (OCA)",
    "website": "https://github.com/OCA/hr-expense",
    "depends": ["hr_expense", "base_exception"],
    "license": "AGPL-3",
    "data": [
        "data/expense_receipt_exception_data.xml",
        "views/product_product_views.xml",
    ],
    "installable": True,
}
