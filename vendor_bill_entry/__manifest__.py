{
    'name': 'Vendor Bill Entry',
    'version': '19.0.1.0.1',
    'summary': 'Access group that can only create and edit its own draft vendor bills',
    'description': """
Adds the "Vendor Bill Entry" group. Its users:

* see only a "Vendor Bills" menu, not the Accounting app;
* can create vendor bills and edit their own bills while they are in draft;
* cannot post, cancel, reset, pay or delete bills;
* cannot see customer invoices, journal entries or other users' bills.

An accountant reviews and posts the drafts from the normal Accounting screens.
""",
    'author': "Fakhraddin A. Sa'ad",
    'license': 'LGPL-3',
    'category': 'Accounting/Accounting',
    'depends': ['account', 'purchase'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'views/menu.xml',
    ],
    'installable': True,
    'application': False,
}
