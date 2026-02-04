
from odoo import fields,models, api
from datetime import date

class CrmFollowUp (models.Model):
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _name = 'crm.followup'

    name = fields.Char(string='Name', required=True)
    notes = fields.Text(string='Notes')
    planned_date=fields.Date(string='Planned follow up date', required=True)
    done_date=fields.Date(string='Date follow up done')
    is_missed=fields.Boolean(string='Is missed', compute='_compute_is_missed', store=True)
    followup_type = fields.Selection([
      ('call', 'Call'),
      ('email', 'Email'),
      ('meeting', 'Meeting'),
      ('whatsapp', 'WhatsApp')
    ], required=True)
    state = fields.Selection([
        ('planned', 'Planned'),
        ('done', 'Done'),
        ('missed', 'Missed'),
    ],default='planned', group_expand="_read_group_stage_ids" )
    tag_ids = fields.Many2many(
        'crm.tag', 'crm_followup_tag_rel', 'followup_id', 'tag_id', string='Tags',
        help="Classify and analyze your lead/opportunity categories like: Training, Service")
    lead_id= fields.Many2one('crm.lead')
    partner_id = fields.Many2one('res.partner')
    user_id= fields.Many2one('res.users', required=True )
    company_id = fields.Many2one('res.company', required=True)
    engagement_score= fields.Integer(string='Engagement score', compute='_compute_engagement_score', store=True
                                     )

    all_followup_count = fields.Integer(compute='_compute_all_followup_count')
    planned_followup_count = fields.Integer(compute='_compute_planned_followup_count')
    missed_followup_count = fields.Integer(compute='_compute_missed_followup_count')
    done_followup_count = fields.Integer(compute='_compute_done_followup_count')

    @api.model
    def _read_group_stage_ids(self, stages, domain, order):

        return [key for key, _ in self._fields['state'].selection]

    @api.depends('state')
    def _compute_is_missed(self):
        for rec in self:
            if rec.state == 'missed':
                rec.is_missed = True
            else:
                rec.is_missed = False
    def _compute_all_followup_count(self):
        for rec in self:
            rec.all_followup_count = rec.env['crm.followup'].search_count([])


    def _compute_planned_followup_count(self):
        for rec in self:
            rec.planned_followup_count = rec.env['crm.followup'].search_count([('state', '=', 'planned')])


    def _compute_missed_followup_count(self):
        for rec in self:
            rec.missed_followup_count = rec.env['crm.followup'].search_count([('state', '=', 'missed')])


    def _compute_done_followup_count(self):
        for rec in self:
            rec.done_followup_count = rec.env['crm.followup'].search_count([('state', '=', 'done')])
    def cron_update_state(self):
        records_ids = self.search([])
        today = date.today()
        for rec in records_ids:
            if rec.done_date == today :
                rec.state = 'done'
            elif rec.planned_date < today and rec.state == 'planned':
                rec.state = 'missed'

                self.env['mail.activity'].create({
                    'activity_type_id': self.env.ref('mail.mail_activity_data_todo').id,
                    'res_model_id': self.env['ir.model']._get('crm.followup').id,
                    'res_id': rec.id,
                    'user_id': rec.user_id.id,
                    'summary': 'Follow-up missed!',
                    'note': 'This follow-up is overdue. Please contact the lead ASAP.',
                    'date_deadline': today,
                })



    @api.depends('state')
    def _compute_engagement_score(self):
        for rec in self:
            if rec.state == 'done':
                rec.engagement_score = 10
            elif rec.state == 'missed':
                rec.engagement_score = -5
            else:
                rec.engagement_score = 0





