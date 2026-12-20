# Vendor Bill Entry

Adds a **Vendor Bill Entry** access group for staff who should only key in vendor bills.

Users in the group:

- see a **Vendor Bills** app instead of Accounting;
- can create vendor bills and edit their own bills while they are in Draft;
- can read their own bills after Accounting confirms them;
- cannot confirm (post), cancel, reset to draft, register payments or delete;
- cannot see customer invoices, journal entries, vendor refunds or other users' bills.

An accountant reviews and confirms the drafts from the normal Accounting screens.

## Setup

1. Install **Vendor Bill Entry** from Apps (Update Apps List first).
2. In Settings > Users, open the user, make them an Internal User with **no** Accounting role,
   and set **Vendor Bills** to **Vendor Bill Entry**.

Intended for purchase agents: give them **Purchase User** plus **Vendor Bill Entry**. They can use
the Purchase app and the **Create Bill** button on a purchase order, and still only see and edit
their own draft bills. Opening the Bills button on another agent's order shows a message instead
of the bills.

The bill restrictions are global record rules, so other roles (Purchase, Expenses, Sales) cannot
widen them. A user who also has an Accounting/Invoicing role keeps their normal accounting rights.

## How it works

- `security/security.xml`: the group and the global record rules (own `in_invoice` bills; edit only in draft).
- `security/ir.model.access.csv`: create/read/write on bills (no delete), lines, and read access to
  journals and reconciliation data the bill form needs.
- `views/menu.xml`: the Vendor Bills menu and window action.
- `models/account_move.py`: server-side block on post, cancel, reset to draft, payment and delete.
- `models/purchase_order.py`: friendly message on the PO Bills button when the bills belong to another user.
  The buttons themselves are already limited to the Invoicing group by Odoo.
