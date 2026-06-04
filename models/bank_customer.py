from odoo import models, fields

class BankCustomer(models.Model):
    _name = 'bank.customer'
    _description = 'Bank Customer'

    name = fields.Char(string='Customer Name')
    email = fields.Char(string='Email')
    phone = fields.Char(string='Phone Number')
    address = fields.Char(string='Address')