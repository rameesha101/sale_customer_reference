from odoo import models, fields, api


class StockPicking(models.Model):
    _inherit = 'stock.picking'

    # Char field
    client_order_ref = fields.Char(string="Customer Reference")

    # Many2one field
    sale_user_id = fields.Many2one(
        'res.users',
        string="Salesperson (From Sale)"
    )

    # One2many field (parent side)
    note_ids = fields.One2many(
        'picking.note',
        'picking_id',
        string="Notes"
    )

    # Many2many field
    tag_ids = fields.Many2many(
        'res.partner.category',
        string="Tags"
    )

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('origin'):
                sale = self.env['sale.order'].search(
                    [('name', '=', vals['origin'])],
                    limit=1
                )
                if sale:
                    vals['client_order_ref'] = sale.client_order_ref
                    vals['sale_user_id'] = sale.user_id.id

        return super().create(vals_list)
