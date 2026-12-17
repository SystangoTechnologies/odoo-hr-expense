# Copyright 2024 Systango Technologies
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl-3.0)

from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    expense_min_description_length = fields.Integer(
        related="company_id.expense_min_description_length",
        readonly=False,
        help="Minimum number of characters required for expense descriptions. "
        "Set to 0 to disable validation.",
    )
