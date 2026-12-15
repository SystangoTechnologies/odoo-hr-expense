# Copyright 2024 Systango Technologies
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl-3.0)

from odoo.exceptions import UserError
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

    def test_submit_without_validation_is_unaffected(self):
        """Test that disabled validation (minimum 0) allows normal submission."""
        # Disable validation
        self.company.expense_min_description_length = 0
        # Create expense with very short description
        expense = self._create_expense("Food", self.expense_employee, self.product_a)
        sheet = self._create_expense_sheet([expense])
        # Should submit without errors
        sheet.action_submit_sheet()
        self.assertEqual(sheet.state, "submit")

    def test_submit_with_valid_description(self):
        """Test that expenses meeting minimum length submit normally."""
        # Create expense with description meeting minimum (15 chars)
        expense = self._create_expense(
            "Team lunch meeting", self.expense_employee, self.product_a
        )
        sheet = self._create_expense_sheet([expense])
        # Should submit without errors
        sheet.action_submit_sheet()
        self.assertEqual(sheet.state, "submit")

    def test_submit_with_short_description_is_blocked(self):
        """Test that short descriptions are rejected with clear error."""
        # Create expense with short description
        expense = self._create_expense("Food", self.expense_employee, self.product_a)
        sheet = self._create_expense_sheet([expense])
        # Should raise UserError
        with self.assertRaises(UserError) as context:
            sheet.action_submit_sheet()
        self.assertIn("too short", str(context.exception))
        self.assertIn("Food", str(context.exception))

    def test_whitespace_is_excluded_from_count(self):
        """Test that leading/trailing whitespace is excluded from character count."""
        # Create expense with whitespace padding (actual content: "Food" = 4 chars)
        expense = self._create_expense(
            "   Food   ", self.expense_employee, self.product_a
        )
        sheet = self._create_expense_sheet([expense])
        # Should raise UserError because stripped length (4) < 15
        with self.assertRaises(UserError) as context:
            sheet.action_submit_sheet()
        self.assertIn("too short", str(context.exception))
        # Verify whitespace was stripped by checking length shown in error
        self.assertIn("(4 characters", str(context.exception))

    def test_multiple_short_descriptions_listed_in_error(self):
        """Test that all failing expenses are listed in the error message."""
        # Create multiple expenses with short descriptions
        expense1 = self._create_expense("Food", self.expense_employee, self.product_a)
        expense2 = self._create_expense("Taxi", self.expense_employee, self.product_a)
        expense3 = self._create_expense(
            "Valid description here", self.expense_employee, self.product_a
        )
        sheet = self._create_expense_sheet([expense1, expense2, expense3])
        # Should raise UserError listing all short expenses
        with self.assertRaises(UserError) as context:
            sheet.action_submit_sheet()
        error_message = str(context.exception)
        self.assertIn("Food", error_message)
        self.assertIn("Taxi", error_message)
        # The valid description should NOT appear in the error
        self.assertNotIn("Valid description here", error_message)

    def test_zero_minimum_disables_validation(self):
        """Test that setting minimum to 0 disables validation completely."""
        # Set minimum to 0
        self.company.expense_min_description_length = 0
        # Create expense with single character description
        expense = self._create_expense("X", self.expense_employee, self.product_a)
        sheet = self._create_expense_sheet([expense])
        # Should submit without errors
        sheet.action_submit_sheet()
        self.assertEqual(sheet.state, "submit")

    def test_blank_description_is_blocked(self):
        """Test that blank/whitespace-only descriptions are blocked."""
        # Create expense with whitespace-only description
        expense = self._create_expense("   ", self.expense_employee, self.product_a)
        sheet = self._create_expense_sheet([expense])
        # Should raise UserError (0 chars after strip < 15)
        with self.assertRaises(UserError) as context:
            sheet.action_submit_sheet()
        self.assertIn("too short", str(context.exception))

    def test_exact_minimum_length_passes(self):
        """Test that description exactly at minimum length passes."""
        # Create description exactly 15 characters
        expense = self._create_expense(
            "123456789012345", self.expense_employee, self.product_a
        )
        sheet = self._create_expense_sheet([expense])
        # Should submit without errors
        sheet.action_submit_sheet()
        self.assertEqual(sheet.state, "submit")

    def test_one_char_below_minimum_is_blocked(self):
        """Test that description one character below minimum is blocked."""
        # Create description with 14 characters (1 below minimum of 15)
        expense = self._create_expense(
            "12345678901234", self.expense_employee, self.product_a
        )
        sheet = self._create_expense_sheet([expense])
        # Should raise UserError
        with self.assertRaises(UserError) as context:
            sheet.action_submit_sheet()
        self.assertIn("too short", str(context.exception))
        self.assertIn("(14 characters", str(context.exception))
