from odoo import models, fields

class PickingNote(models.Model):
    _name = 'picking.note'
    _description = 'Picking Notes'
    _order = 'date desc'

    picking_id = fields.Many2one(
        'stock.picking',
        string="Delivery",
        ondelete='cascade',
        required=True
    )

    note = fields.Text(string="Note", required=True)

    date = fields.Datetime(
        string="Date",
        default=fields.Datetime.now,
        readonly=True
    )
