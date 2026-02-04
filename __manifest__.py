{
    'name': 'Follow-Up Tracker',
    'version': '17.0.0.1.0',
    'summary': 'This app ensures every lead/customer gets follow-ups, tracks their status, and gives managers visibility.',
    'description': """
    """,
    'author': 'Oussama',
    'category': 'Tools',
    'depends': ['base','crm','mail'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'views/crm_followup_base_menu.xml',
        'views/crm_followup_dashboard_view.xml',
        'views/crm_followup_view.xml',
        'views/crm_lead_view.xml',
        ],
    'assets': {
        'web.assets_backend': [
            'followUps_app/static/src/css/followup_type.css'
        ],
        'web.report_assets_common': []
    },
    'images': [],
    'application': True,
    'installable': True,
    'license': 'LGPL-3',
}