{
    'name': 'Library Demo',
    'summary': 'Demo module: books with discounted price and validation',
    'version': '19.0.1.0.0',
    'category': 'Tools',
    'author': 'Odoo School Student',
    'license': 'LGPL-3',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/library_book_views.xml',
    ],
    'installable': True,
    'application': True,
}
