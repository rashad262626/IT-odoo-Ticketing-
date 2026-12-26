from odoo import models, fields


class ITTicket(models.Model):
    _name = 'it_ticketing.it_ticketing'
    _description = 'IT Support Ticket'

    name = fields.Char(
        string='Subject',
        required=True
    )

    description = fields.Text(
        string='Description'
    )

    assigned_to = fields.Many2one(
        'res.users',
        string='Assigned To'
    )

    priority = fields.Selection([
        ('0', 'Low'),
        ('1', 'Normal'),
        ('2', 'High'),
        ('3', 'Urgent'),
    ], string='Priority', default='1')

    state = fields.Selection([
        ('new', 'New'),
        ('progress', 'In Progress'),
        ('resolved', 'Resolved'),
        ('closed', 'Closed'),
    ], string='Status', default='new')
