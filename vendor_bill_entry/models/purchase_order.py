from odoo import _, models
from odoo.exceptions import UserError


class PurchaseOrder(models.Model):
    _inherit = 'purchase.order'

    def action_view_invoice(self, invoices=False):
        """Vendor Bill Entry users only see the bills they entered themselves.

        When the bills of an order were entered by someone else, the user sees
        none of them and Odoo's own action would crash, so explain instead.
        """
        if not invoices and self.env['account.move']._vendor_bill_entry_restricted():
            self.invalidate_model(['invoice_ids'])
            if not self.invoice_ids:
                raise UserError(_(
                    "The bills of this purchase order were entered by another "
                    "user. Please ask Accounting if you need to see them."
                ))
        return super().action_view_invoice(invoices=invoices)
