from odoo import models, fields, api

class Task(models.Model):
    _name = 'my.task'
    _description = 'Task'
    _rec_name = 'name'
    _order = 'deadline asc'

    name = fields.Char(string='Task Name', required=True)
    description = fields.Text(string='Description')
    deadline = fields.Date(string='Deadline')

    project_id = fields.Many2one('my.project', string='Project', ondelete='cascade')
    stage_id = fields.Many2one('my.task.stage', string='Stage')
    tag_ids = fields.Many2many('my.task.tag', string='Tags')
    team_ids = fields.Many2many('my.team', string='Teams')
    user_ids = fields.Many2many('res.users', string='Assignees')

    def _get_default_stage(self):
        Stage = self.env['my.task.stage']
        default_stage = Stage.search([('is_default', '=', True)], limit=1)
        return default_stage.id if default_stage else False

    def action_mark_done(self):
        done_stage = self.env['my.task.stage'].search([('is_done', '=', True)], limit=1)
        if done_stage:
            self.write({'stage_id': done_stage.id})
        return True

    def action_mark_in_progress(self):
        in_progress_stage = self.env['my.task.stage'].search([
            ('is_done', '=', False),
            ('is_default', '=', False)
        ], limit=1)
        if in_progress_stage:
            self.write({'stage_id': in_progress_stage.id})
        return True

    def action_assign_to_me(self):
        self.write({'user_ids': [(4, self.env.user.id)]})
        return True
