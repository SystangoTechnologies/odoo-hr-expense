# Copyright 2024 Systango Technologies
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl-3.0)

from odoo.exceptions import UserError, ValidationError
from odoo.tests import Form, tagged

from odoo.addons.hr_expense.tests.common import TestExpenseCommon


@tagged("-at_install", "post_install")
class TestHrExpenseDescriptionValidation(TestExpenseCommon):
    """Test expense description length validation."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        # Set up minimum description length for the company
        cls.company = cls.company_data["company"]
        cls.company.expense_min_description_length = 15

    def _create_expense(self, description, employee, product):
        """Helper method to create an expense with a given description."""
        with Form(self.env["hr.expense"]) as expense_form:
            expense_form.name = description
            expense_form.employee_id = employee
            expense_form.product_id = product
        expense = expense_form.save()
        expense.tax_ids = False  # Remove taxes for simpler testing
        return expense

    def _create_expense_sheet(self, expenses):
        """Helper method to create an expense sheet with given expenses."""
        expense_ids = [(6, 0, [e.id for e in expenses])]
        sheet = self.env["hr.expense.sheet"].create(
            {
                "name": "Test Expense Report",
                "employee_id": self.expense_employee.id,
                "expense_line_ids": expense_ids,
            }
        )
        return sheet

    def test_default_configuration(self):
        """Verify default minimum description length is 15 on res.company."""
        company = self.env["res.company"].create({"name": "Test Company Default"})
        self.assertEqual(company.expense_min_description_length, 15)

    def test_negative_configuration_raises_validation_error(self):
        """Verify setting negative minimum description length raises ValidationError."""
        with self.assertRaises(ValidationError):
            self.company.expense_min_description_length = -1

    def test_submit_sheet_valid_description(self):
        """Verify expense with description length >= 15 allows action_submit_sheet."""
        expense = self._create_expense(
            "Dinner with Acme Corp team", self.expense_employee, self.product_a
        )
        sheet = self._create_expense_sheet([expense])
        sheet.action_submit_sheet()
        self.assertEqual(sheet.state, "submit")

    def test_submit_sheet_short_description_blocked(self):
        """Verify short description raises UserError and leaves sheet in draft."""
        expense = self._create_expense("Food", self.expense_employee, self.product_a)
        sheet = self._create_expense_sheet([expense])
        with self.assertRaises(UserError):
            sheet.action_submit_sheet()
        self.assertEqual(sheet.state, "draft")

    def test_submit_sheet_whitespace_handling(self):
        """Verify whitespace is stripped before evaluating length."""
        expense_short = self._create_expense(
            "   Food   ", self.expense_employee, self.product_a
        )
        sheet_short = self._create_expense_sheet([expense_short])
        with self.assertRaises(UserError):
            sheet_short.action_submit_sheet()
        self.assertEqual(sheet_short.state, "draft")

        expense_valid = self._create_expense(
            "   Valid description with fifteen chars   ",
            self.expense_employee,
            self.product_a,
        )
        sheet_valid = self._create_expense_sheet([expense_valid])
        sheet_valid.action_submit_sheet()
        self.assertEqual(sheet_valid.state, "submit")

    def test_submit_sheet_disabled_validation(self):
        """Verify setting min length to 0 allows short description submission."""
        self.company.expense_min_description_length = 0
        expense = self._create_expense("Taxi", self.expense_employee, self.product_a)
        sheet = self._create_expense_sheet([expense])
        sheet.action_submit_sheet()
        self.assertEqual(sheet.state, "submit")

    def test_submit_expenses_direct_validation(self):
        """Verify action_submit_expenses directly validates description length."""
        expense_short = self._create_expense(
            "Food", self.expense_employee, self.product_a
        )
        with self.assertRaises(UserError):
            expense_short.action_submit_expenses()

        expense_valid = self._create_expense(
            "Dinner with Acme Corp team", self.expense_employee, self.product_a
        )
        res = expense_valid.action_submit_expenses()
        self.assertTrue(res)
