from odoo import api, fields, models

class CrmFollowupDashboard(models.Model):
    _name = 'crm.followup.dashboard'


    all_followup_count = fields.Integer(compute='_compute_all_followup_count')
    planned_followup_count = fields.Integer(compute='_compute_planned_followup_count')
    missed_followup_count = fields.Integer(compute='_compute_missed_followup_count')
    done_followup_count = fields.Integer(compute='_compute_done_followup_count')

    def _compute_all_followup_count(self):
        for rec in self:
            rec.all_followup_count = rec.env['crm.followup'].search_count()
        print(rec.all_followup_count)

    def _compute_planned_followup_count(self):
            for rec in self:
                rec.planned_followup_count = rec.env['crm.followup'].search_count([('state', '=', 'planned')])
            print(rec.planned_followup_coun)
    def _compute_missed_followup_count(self):
             for rec in self:
                 rec.missed_followup_count = rec.env['crm.followup'].search_count([('state', '=', 'missed')])
             print(rec.missed_followup_count)
    def _compute_done_followup_count(self):
            for rec in self:
                rec.done_followup_count = rec.env['crm.followup'].search_count([('state', '=', 'done')])
            print(rec.done_followup_count)

