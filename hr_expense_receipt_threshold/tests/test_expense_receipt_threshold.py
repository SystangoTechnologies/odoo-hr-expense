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

    def test_expense_above_threshold_without_receipt_blocked(self):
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
        result = sheet.action_submit_sheet()
        # Should return a popup action (exceptions detected)
        self.assertIsNotNone(result)
        self.assertEqual(result.get("type"), "ir.actions.act_window")

    def test_expense_above_threshold_with_attachment_submits(self):
        """Expense above threshold with attachment should submit."""
        self.exception_rule.active = True

        # Create an attachment
        attachment = self.env["ir.attachment"].create(
            {
                "name": "receipt.pdf",
                "datas": "VGhpcyBpcyBhIHRlc3QgcmVjZWlwdA==",
                "res_model": "hr.expense",
            }
        )

        expense_line = self.ExpenseLine.create(
            {
                "employee_id": self.employee_id.id,
                "name": "Parking fee",
                "product_id": self.expense_product.id,
                "total_amount": 25.0,
                "date": self.date_expense,
            }
        )

        # Set the attachment to the expense
        attachment.res_id = expense_line.id
        expense_line.message_main_attachment_id = attachment

        sheet = self.ExpenseSheet.create(
            {
                "employee_id": self.employee_id.id,
                "name": "Test Expense Sheet",
                "expense_line_ids": [Command.link(expense_line.id)],
            }
        )
        result = sheet.action_submit_sheet()
        # Should not return a popup action
        self.assertIsNone(result)

    def test_product_with_zero_threshold_always_requires_receipt(self):
        """Product with threshold 0 should always require receipt."""
        self.exception_rule.active = True
        sheet = self.ExpenseSheet.create(
            {
                "employee_id": self.employee_id.id,
                "name": "Test Expense Sheet",
                "expense_line_ids": [
                    Command.create(
                        {
                            "employee_id": self.employee_id.id,
                            "name": "Travel expense",
                            "product_id": self.expense_product_zero.id,
                            "total_amount": 5.0,
                            "date": self.date_expense,
                        },
                    )
                ],
            }
        )
        result = sheet.action_submit_sheet()
        # Should return a popup action (receipt required for threshold 0)
        self.assertIsNotNone(result)
        self.assertEqual(result.get("type"), "ir.actions.act_window")

    def test_deactivating_exception_rule_allows_all_expenses(self):
        """Deactivating the exception rule should allow all expenses."""
        self.exception_rule.active = False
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
                            "total_amount": 50.0,
                            "date": self.date_expense,
                        },
                    )
                ],
            }
        )
        result = sheet.action_submit_sheet()
        # Should not return a popup action
        self.assertIsNone(result)
