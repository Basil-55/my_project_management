# -*- coding: utf-8 -*-
# from odoo import http


# class MyProjectManagement(http.Controller):
#     @http.route('/my_project_management/my_project_management', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/my_project_management/my_project_management/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('my_project_management.listing', {
#             'root': '/my_project_management/my_project_management',
#             'objects': http.request.env['my_project_management.my_project_management'].search([]),
#         })

#     @http.route('/my_project_management/my_project_management/objects/<model("my_project_management.my_project_management"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('my_project_management.object', {
#             'object': obj
#         })

