from odoo import fields, models

class CrmLead(models.Model):
    _name = 'crm.lead'
    _inherit = 'crm.lead'
    followup_count = fields.Integer(compute='_compute_followup_count')
    def _compute_followup_count(self):
        for rec in self:
            rec.followup_count = rec.env['crm.followup'].search_count([('lead_id', '=', rec.id)])


    def action_open_followups(self):
        return {
            'name': 'Follow-ups',
            'type': 'ir.actions.act_window',
            'res_model': 'crm.followup',
            'view_mode': 'tree,form',
            'domain': [('lead_id', 'in', self.ids)],
        }