from odoo import fields, models
from odoo.exceptions import UserError


class EstatePropertyOffer(models.Model):
    _name = "estate.property.offer"
    _description = "Gayrimenkul Teklif Tablosu"

    price = fields.Float()
    partner_id = fields.Many2one("res.partner")
    property_id = fields.Many2one("estate.property")
    status = fields.Selection(
        selection=[
            ('accepted', 'Teklif Kabul Edildi'),
            ('refused', 'Teklif Reddedildi')
        ]
    )

    def refuse_offer(self):
        for record in self:
            if record.status == 'accepted':
                raise UserError("Kabul edilmiş teklifi reddedemezsiniz")
            else:
                record.status = 'refused'

    def accept_offer(self):
        for record in self:
            if record.property_id.state == 'offer_accepted':
                raise UserError("Bu Gayrimenkulun zaten kabul edilmis teklifi var")
            record.status = 'accepted'
            record.property_id.write({
                "buyer_id": record.partner_id.id,
                "selling_price": record.price,
                "state": "offer_accepted",
            })

 
    _check_offer_price = models.Constraint(
        'CHECK(price > 0)' ,
        'teklif fiyat 0dan buyuk olmali'
            
        )
