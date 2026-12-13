# Copyright 2014 Serv. Tecnol. Avanzados (http://www.serviciosbaeza.com)
#                       Pedro M. Baeza <pedro.baeza@serviciosbaeza.com>
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import UserError


class HrExpenseSheet(models.Model):
    _inherit = "hr.expense.sheet"
    _rec_name = "number"

    number = fields.Char(required=True, default="/", readonly=True, copy=False)

    @api.model_create_multi
    def create(self, vals_list):
        # When copying a record, copy=False on the number field causes create()
        # to be called with the default value "/", triggering sequence generation.
        for vals in vals_list:
            if vals.get("number", "/") == "/":
                number = self.env["ir.sequence"].next_by_code("hr.expense.sheet")
                if not number:
                    raise UserError(
                        _(
                            "Expense report sequence not found. Please ensure the "
                            "'Expense report sequence' (code: hr.expense.sheet) "
                            "exists in Settings > Technical > Sequences & "
                            "Identifiers > Sequences."
                        )
                    )
                vals["number"] = number
        return super().create(vals_list)
