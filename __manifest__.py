{
    'name': 'Sale Customer Reference',
    'version': '1.0',
    'summary': 'Adds customer reference, salesperson, and picking notes to stock pickings',
    'author': 'Rameesha.p',
    'license': 'LGPL-3',
    'depends': ['sale', 'stock'],
    'data': [
        'security/ir.model.access.csv',
        'views/picking_note_wizard_view.xml',
        'views/stock_picking_view.xml',
        'views/sale_order_view.xml',
        
    ],
    'installable': True,
    'application': False,
}
