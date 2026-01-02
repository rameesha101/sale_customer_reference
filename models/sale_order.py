from odoo import models

class SaleOrder(models.Model):
    _inherit = 'sale.order'

    def _prepare_picking(self):
        res = super()._prepare_picking()
        res['client_order_ref'] = self.client_order_ref
        return res
