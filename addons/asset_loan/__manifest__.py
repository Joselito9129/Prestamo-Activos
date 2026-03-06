{
    'name': 'Asset Loan',
    'version': '1.0',
    'depends': ['base', 'mail'],
    'data': [
        'security/ir.model.access.csv',
        'data/sequence.xml',
        'report/asset_loan_report.xml',
        'report/asset_loan_templates.xml',
        'views/views.xml',
        'views/res_users_views.xml',
    ],
    'installable': True,
    'application': True,
}