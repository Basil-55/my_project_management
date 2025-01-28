from odoo import models, fields, api

class Project(models.Model):
    _name = 'my.project'
    _description = 'Project'
    _rec_name = 'name'
    _order = 'create_date desc'

    name = fields.Char(string='Project Name', required=True)
    code = fields.Char(string='Project Code', required=True)
    description = fields.Text(string='Description')
    start_date = fields.Date(string='Start Date', required=True, default=fields.Date.today)
    end_date = fields.Date(string='Expected End Date')

    task_ids = fields.One2many('my.task', 'project_id', string='Tasks')
    team_ids = fields.Many2many('my.team', string='Teams')
    manager_id = fields.Many2one('res.users', string='Project Manager')

    task_count = fields.Integer(string='Total Tasks', compute='_compute_task_stats')
    completed_task_count = fields.Integer(string='Completed Tasks', compute='_compute_task_stats')
    overdue_task_count = fields.Integer(string='Overdue Tasks', compute='_compute_task_stats')
    progress = fields.Float(string='Progress', compute='_compute_task_stats')

    @api.depends('task_ids.stage_id', 'task_ids.deadline')
    def _compute_task_stats(self):
        for project in self:
            total = len(project.task_ids)
            project.task_count = total

            completed = len(project.task_ids.filtered(lambda t: t.stage_id and t.stage_id.is_done))
            project.completed_task_count = completed

            today = fields.Date.today()
            overdue = len(project.task_ids.filtered(
                lambda t: (not t.stage_id or not t.stage_id.is_done) and t.deadline and t.deadline < today
            ))
            project.overdue_task_count = overdue

            if total > 0:
                project.progress = (completed / total) * 100
            else:
                project.progress = 0.0

    def action_duplicate_project(self):
        self.ensure_one()
        new_project = self.copy({
            'name': f"{self.name} (Copy)",
            'code': f"{self.code}-COPY",
            'task_ids': []
        })
        for task in self.task_ids:
            task.copy({'project_id': new_project.id})
        return {
            'type': 'ir.actions.act_window',
            'name': 'Project',
            'res_model': 'my.project',
            'res_id': new_project.id,
            'view_mode': 'form',
            'target': 'current',
        }

    def action_view_tasks(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Tasks',
            'res_model': 'my.task',
            'view_mode': 'tree,form',
            'domain': [('project_id', '=', self.id)],
            'context': {'default_project_id': self.id},
            'target': 'current',
        }
