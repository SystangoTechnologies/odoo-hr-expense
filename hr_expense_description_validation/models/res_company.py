# Copyright 2024 Systango Technologies
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl-3.0)

from odoo import fields, models


class ResCompany(models.Model):
    _inherit = "res.company"

    expense_min_description_length = fields.Integer(
        string="Minimum Description Length",
        default=15,
        help="Minimum number of characters required for expense descriptions. "
        "Set to 0 to disable validation.",
    )
