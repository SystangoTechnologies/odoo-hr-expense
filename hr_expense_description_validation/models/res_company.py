# Copyright 2024 Systango Technologies
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl-3.0)

from odoo import api, fields, models
from odoo.exceptions import ValidationError
from odoo.tools.translate import _


class ResCompany(models.Model):
    _inherit = "res.company"

    expense_min_description_length = fields.Integer(
        string="Minimum Expense Description Length",
        default=15,
        help="Minimum character length required for expense descriptions upon "
        "submission (excluding leading and trailing spaces). "
        "Set to 0 to disable this validation.",
    )

    @api.constrains("expense_min_description_length")
    def _check_expense_min_description_length(self):
        for company in self:
            if company.expense_min_description_length < 0:
                raise ValidationError(
                    _("Minimum Expense Description Length must be non-negative.")
                )
