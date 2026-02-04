from odoo import fields, models

class CrmFollowupScore(models.Model):
    _name = 'crm.followup.score'
    name = fields.Char(string='Name', required=True)
    min_value = fields.Char(string='Min_value', help='Minimum score', required=True)
    max_value = fields.Char(string='Max_value', help='Maximum score', required=True)