{
    'name': 'Training Management',
    'version': '18.0.0.0',
    'summary': '',
    'description': 'training Management',
    'category': 'Relationship',
    'author': 'Rahul Pandey',
    'website': 'https://yourwebsite.com',
    'depends': ['base','mail',],
    'data': [
        'security/ir.model.access.csv',
        'security/training_groups.xml',
        'views/session.xml',
        'views/inheritpartner.xml',
        'views/attendance.xml',
        'views/menu.xml',
        'report/report_training_session.xml',


    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
