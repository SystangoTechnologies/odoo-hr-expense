# Copyright 2024 Systango Technologies
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl-3.0)

from odoo import models
from odoo.exceptions import UserError
from odoo.tools.translate import _


class HrExpenseSheet(models.Model):
    _inherit = "hr.expense.sheet"

    def action_submit_sheet(self):
        """Validate expense description length before submission.

        If minimum description length is configured (> 0), check each expense
        line's description. Strip whitespace before counting characters.
        Raise UserError with list of expenses that fail validation.
        """
        min_length = self.company_id.expense_min_description_length
        if min_length > 0:
            short_expenses = []
            for expense in self.expense_line_ids:
                description = (expense.name or "").strip()
                if len(description) < min_length:
                    short_expenses.append(
                        {
                            "name": expense.name,
                            "length": len(description),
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
                        min_length=min_length,
                        expense_list=expense_list,
                    )
                )
        return super().action_submit_sheet()
