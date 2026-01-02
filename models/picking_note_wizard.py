from odoo import models, fields,api

class PickingNoteWizard(models.TransientModel):
    _name = 'picking.note.wizard'
    _description = 'Add Note to Picking'

    picking_id = fields.Many2one(
        'stock.picking',
        string="Delivery Order",
        required=True
    )

    note = fields.Text(string="Note")
    date = fields.Datetime(string="Date", default=fields.Datetime.now)
    
    def action_add_note(self):
        self.env['picking.note'].create({
            'picking_id': self.picking_id.id,
            'note': self.note,
            'date': self.date,
        })
