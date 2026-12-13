# Copyright 2024 Odoo Community Association (OCA)
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from datetime import datetime, timezone

from odoo import Command
from odoo.tests.common import TransactionCase
from odoo.tools import DEFAULT_SERVER_DATETIME_FORMAT


class TestExpenseReceiptThreshold(TransactionCase):
    def setUp(self):
        super().setUp()
        self.ExpenseSheet = self.env["hr.expense.sheet"]
        self.ExpenseLine = self.env["hr.expense"]
        self.employee_id = self.env.ref("hr.employee_admin")
        self.date_expense = datetime.now(tz=timezone.utc).strftime(
            DEFAULT_SERVER_DATETIME_FORMAT
        )

        # Create an expense product with threshold
        self.expense_product = self.env["product.product"].create(
            {
                "name": "Test Parking Expense",
                "type": "service",
                "can_be_expensed": True,
                "receipt_threshold": 20.0,
            }
        )

        # Create an expense product with threshold 0 (always requires receipt)
        self.expense_product_zero = self.env["product.product"].create(
            {
                "name": "Test Travel Expense",
                "type": "service",
                "can_be_expensed": True,
                "receipt_threshold": 0.0,
            }
        )

        # Get the exception rule
        self.exception_rule = self.env.ref(
            "hr_expense_receipt_threshold.excep_receipt_threshold"
        )

    def test_expense_below_threshold_without_receipt_submits(self):
        """Expense below threshold without receipt should submit."""
        self.exception_rule.active = True
        sheet = self.ExpenseSheet.create(
            {
                "employee_id": self.employee_id.id,
                "name": "Test Expense Sheet",
                "expense_line_ids": [
                    Command.create(
                        {
                            "employee_id": self.employee_id.id,
                            "name": "Parking fee",
                            "product_id": self.expense_product.id,
                            "total_amount": 15.0,
                            "date": self.date_expense,
                        },
                    )
                ],
            }
        )
        result = sheet.action_submit_sheet()
        # Should not return a popup action
        self.assertIsNone(result)

    def test_expense_at_threshold_without_receipt_blocked(self):
        """Expense at threshold without receipt should be blocked."""
        self.exception_rule.active = True
        sheet = self.ExpenseSheet.create(
            {
                "employee_id": self.employee_id.id,
                "name": "Test Expense Sheet",
                "expense_line_ids": [
                    Command.create(
                        {
                            "employee_id": self.employee_id.id,
                            "name": "Parking fee",
                            "product_id": self.expense_product.id,
                            "total_amount": 20.0,
                            "date": self.date_expense,
                        },
                    )
                ],
            }
        )
        result = sheet.action_submit_sheet()
        # Should return a popup action (exceptions detected)
        self.assertIsNotNone(result)
        self.assertEqual(result.get("type"), "ir.actions.act_window")

    def test_expense_above_threshold_blocked(self):
        """Expense above threshold without receipt should be blocked."""
        self.exception_rule.active = True
        sheet = self.ExpenseSheet.create(
            {
                "employee_id": self.employee_id.id,
                "name": "Test Expense Sheet",
                "expense_line_ids": [
                    Command.create(
                        {
                            "employee_id": self.employee_id.id,
                            "name": "Parking fee",
                            "product_id": self.expense_product.id,
                            "total_amount": 25.0,
                            "date": self.date_expense,
                        },
                    )
                ],
            }
        )
        self.assertIsNotNone(sheet.action_submit_sheet())
