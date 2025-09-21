from odoo import fields, models, api
from odoo.exceptions import ValidationError, UserError
from datetime import datetime

class Trainingsession(models.Model):
    _name = 'training.session'
    _description = 'details about training session'

    name = fields.Char(string="Name/title")
    start_date = fields.Date(string="Start Date")
    end_date = fields.Date(string="End Date")
    trainer_id = fields.Many2one('res.partner',string='Trainer',domain=[('is_trainer', '=', True)])
    student_ids = fields.Many2many('res.partner', string='Students',domain=[('is_student', '=', True)])
    stage = fields.Selection([
        ('draft', 'Draft'),
        ('ongoing', 'Ongoing'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled')
    ], default='draft', tracking=True)
    attendance_ids = fields.One2many('trainee.attendance','session_id',string='Attendances')
    attendance_count = fields.Integer(string='Attendances', compute='_compute_attendance_count')

#===========================pahele count krte hai======================================
    def _compute_attendance_count(self):
        for rec in self:
            rec.attendance_count = len(rec.attendance_ids)
#================================session start==========================================
    def start_session(self):
        for rec in self:
            if rec.stage != 'draft':
                raise UserError('Only draft sessions can be started.')
            self.env['trainee.attendance'].sudo().create([
                {'session_id': rec.id,
                 'student_id': student.id,
                 'pre_abs': 'present'} for student in rec.student_ids
            ])
            rec.write({
                'stage': 'ongoing',
                'start_date': rec.start_date or fields.Date.context_today(self),
            })
# =====================complete session============================================
    def complete_session(self):
        for rec in self:
            if rec.stage != 'ongoing':
                raise UserError('Only ongoing sessions can be completed.')
            rec.write({
                'stage': 'completed',
                'end_date': fields.Date.context_today(self),
            })
#===============================session cancel===============================================
    def cancel_session(self):
        for rec in self:
            if rec.stage not in ['draft', 'ongoing']:
                raise UserError("Only Draft or Ongoing sessions can be cancelled.")
            rec.write({
                'stage': 'cancelled',
            })

    # ================attendances count special button ke liye========================
    def action_view_attendances(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Attendances',
            'view_mode': 'list,form',
            'res_model': 'trainee.attendance',
            'domain': [('session_id', '=', self.id)],
            'context': {'default_session_id': self.id},
        }




