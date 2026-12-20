from odoo import _, models
from odoo.exceptions import AccessError


class AccountMove(models.Model):
    _inherit = 'account.move'

    def _vendor_bill_entry_restricted(self):
        """True for users who have Vendor Bill Entry and no Invoicing role."""
        user = self.env.user
        return (
            not self.env.su
            and user.has_group('vendor_bill_entry.group_vendor_bill_entry')
            and not user.has_group('account.group_account_invoice')
        )

    def _vendor_bill_entry_check(self, action):
        """Block an action for users who only have the Vendor Bill Entry group.

        The buttons are already hidden for them (they need the Invoicing group),
        this guards every other route: server actions, imports, RPC calls.
        """
        if self._vendor_bill_entry_restricted():
            raise AccessError(_(
                "You are not allowed to %(action)s vendor bills. "
                "Please ask Accounting to do it.",
                action=action,
            ))

    def _post(self, soft=True):
        self._vendor_bill_entry_check(_("post"))
        return super()._post(soft=soft)

    def unlink(self):
        self._vendor_bill_entry_check(_("delete"))
        return super().unlink()

    def button_cancel(self):
        self._vendor_bill_entry_check(_("cancel"))
        return super().button_cancel()

    def button_draft(self):
        self._vendor_bill_entry_check(_("reset to draft"))
        return super().button_draft()

    def action_register_payment(self):
        self._vendor_bill_entry_check(_("register payments on"))
        return super().action_register_payment()
