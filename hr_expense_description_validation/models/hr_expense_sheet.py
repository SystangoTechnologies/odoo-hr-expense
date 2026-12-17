# Copyright 2024 Systango Technologies
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl-3.0)

from odoo import models


class HrExpenseSheet(models.Model):
    _inherit = "hr.expense.sheet"

    def action_submit_sheet(self):
        self.expense_line_ids._validate_description_length()
        return super().action_submit_sheet()
