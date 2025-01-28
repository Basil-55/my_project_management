from odoo import models, fields

class TaskStage(models.Model):
    _name = 'my.task.stage'
    _description = 'Task Stage'
    _order = 'sequence, id'

    name = fields.Char(string='Stage Name', required=True)
    sequence = fields.Integer(string='Sequence', default=10)
    is_done = fields.Boolean(string='Is Done Stage', default=False)
    is_default = fields.Boolean(string='Is Default Stage', default=False)

    task_ids = fields.One2many('my.task', 'stage_id', string='Tasks')
