# Copyright 2024 Systango Technologies
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl-3.0)

from odoo import models
from odoo.exceptions import UserError
from odoo.tools.translate import _


class HrExpense(models.Model):
    _inherit = "hr.expense"

    def _validate_description_length(self):
        short_expenses = []
        for expense in self:
            min_length = expense.company_id.expense_min_description_length
            if min_length > 0:
                stripped_len = len((expense.name or "").strip())
                if stripped_len < min_length:
                    short_expenses.append(
                        {
                            "name": expense.name,
                            "length": stripped_len,
                            "minimum": min_length,
                        }
                    )
        if short_expenses:
            expense_list = "\n".join(
                [
                    _(
                        "- '%(name)s' (%(length)d chars, min: %(minimum)d)",
                        name=exp["name"],
                        length=exp["length"],
                        minimum=exp["minimum"],
                    )
                    for exp in short_expenses
                ]
            )
            raise UserError(
                _(
                    "The following expense descriptions are too short "
                    "(minimum %(min_length)d characters):\n%(expense_list)s",
                    min_length=short_expenses[0]["minimum"],
                    expense_list=expense_list,
                )
            )

    def action_submit_expenses(self):
        self._validate_description_length()
        return super().action_submit_expenses()
