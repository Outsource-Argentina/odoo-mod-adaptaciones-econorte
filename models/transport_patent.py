from odoo import models, fields

class TransportPatent(models.Model):
    _inherit = 'transport.patent'

    active = fields.Boolean(
        string="Activo",
        default=True
    )

class TransportTransport(models.Model):
    _inherit = 'transport.transport'

    active = fields.Boolean(
        string="Activo",
        default=True
    )