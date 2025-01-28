{
    'name': 'Project Management System',
    'version': '1.0',
    'summary': 'Manage projects, tasks, teams, and more',
    'category': 'Project Management',
    'author': 'You',
    'depends': ['base', 'mail'],
    'data': [
        'security/ir.model.access.csv',
        'views/project_views.xml',
        'views/task_views.xml',
        'views/team_views.xml',
        'views/task_stage_views.xml',
        'views/task_tag_views.xml',
        'views/menu_views.xml',
    ],
    'installable': True,
    'application': True,
}



