
from odoo import models, fields

class Team(models.Model):
    _name = 'my.team'
    _description = 'Team'
    _rec_name = 'name'

    name = fields.Char(string='Team Name', required=True)
    description = fields.Text(string='Description')
    leader_id = fields.Many2one('res.users', string='Team Leader')
    member_ids = fields.Many2many('res.users', string='Members')
    project_ids = fields.Many2many('my.project', string='Projects')
    task_ids = fields.Many2many('my.task', string='Tasks')

