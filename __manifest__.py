# -*- coding: utf-8 -*-
{
    'name': 'Maintenance Monthly Report',
    'version': '16.0.1.0.0',
    'category': 'Reporting',
    'summary': 'Generate PDF report using wizard',
    'description': """
        Generate PDF reports using a wizard in Odoo 16.
        User selects filters and downloads a report.
    """,
    'author': 'Mohamed Yehya',
    'website': 'https://github.com/mohamed111-we',
    'depends': [
        'base',
        'maintenance_customize',
        'maintenance',
        'web',
    ],

    'data': [
        # Security
        'security/ir.model.access.csv',

        # Wizard
        'wizard/maintenance_report_menu.xml',

        # Reports
        'reports/report_maintenance.xml',

        # Views
        'views/menu.xml',

    ],
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}
