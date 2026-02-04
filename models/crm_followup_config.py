from odoo import fields, models

class CrmFollowupConfig(models.Model):
    _name = 'crm.followups.config'
    name = fields.Char(string='Name', required=True)
    default_days=fields.Integer(string='Default Days',help='Default follow-up due days', required=True)
    notify_manager=fields.Boolean(string='notification',help='Send manager notification', required=True)