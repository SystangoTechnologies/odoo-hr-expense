# Copyright 2024 Odoo Community Association (OCA)
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import fields, models


class ProductProduct(models.Model):
    _inherit = "product.product"

    receipt_threshold = fields.Float(
        default=0.0,
        help="Minimum amount requiring a receipt. "
        "Expenses below this amount can be submitted without a receipt. "
        "Set to 0 to always require a receipt.",
    )
