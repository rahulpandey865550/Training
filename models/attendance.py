from odoo import fields, models, api
from odoo.exceptions import ValidationError, UserError

class Traineeattendance(models.Model):
    _name = 'trainee.attendance'
    _description = 'to check attendance of trainee'

    session_id = fields.Many2one('training.session',string='Session')
    student_id = fields.Many2one('res.partner',string='Student')
    pre_abs   =  fields.Selection([('absent','Absent'),('present','Present')],string="Present/Absent",default="absent")