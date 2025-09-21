from odoo import fields, models, api

class Inheritpartner(models.Model):
    _inherit = 'res.partner'
    _description = 'create partner'

    is_student = fields.Boolean(string='Is a Student')
    is_trainer = fields.Boolean(string='Is a Trainer')
    is_school = fields.Boolean(string='Is a School')