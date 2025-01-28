from odoo import models, fields

class TaskTag(models.Model):
    _name = 'my.task.tag'
    _description = 'Task Tag'
    _rec_name = 'name'

    name = fields.Char(string='Tag Name', required=True)
    color = fields.Integer(string='Color')
    task_ids = fields.Many2many('my.task', string='Tasks')

