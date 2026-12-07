from odoo import api, fields, models
from odoo.exceptions import UserError, ValidationError
from odoo.tools import float_is_zero, float_compare


class EstateProperty(models.Model):
    _name = "estate.property"
    _description = "Gayrimenkul Tablosu"

    #gayrimenkul tbalosu

    name = fields.Char()
    description = fields.Text()
    date_availability = fields.Date()
    expected_price= fields.Float()
    selling_price = fields.Float()
    bedrooms = fields.Integer()
    living_area = fields.Integer()
    has_garden  = fields.Boolean()
    garden_area = fields.Integer()
    total_area = fields.Integer(compute="_compute_total_area")
    property_type_id = fields.Many2one("estate.property.type")
    buyer_id = fields.Many2one("res.partner", string="Musteri")
    sales_person_id = fields.Many2one("res.users", string="Emlakci")
    offer_ids = fields.One2many("estate.property.offer","property_id")
    tag_ids = fields.Many2many("estate.property.tag")
    state = fields.Selection(
        selection =[('new','Yeni'),('offer_received',"Teklif Alindi"),('offer_accepted','Teklif Kabul Edildi'),('sold',
        'Satildi'),('cancelled','Iptal Edildi')] , default='new')

    @api.depends("living_area","garden_area")
    def _compute_total_area(self):
        for record in self:
            record.total_area = record.garden_area + record.living_area

    def sell_property(self):
        for record in self:
            if record.state == 'cancelled':
                raise UserError("Iptal Edilmis Gayrimenkuller Satilamaz")
            else:
                 record.state = 'sold'
            
    def cancel_property(self):
            for record in self:
              if record.state == 'sold':
                raise UserError("satilmiş Gayrimenkuller iptal edilemez")
            else:
                 record.state = 'cancelled'

    _check_expected_price = models.Constraint(
        'CHECK(expected_price > 0)' ,
        'beklenen fiyat 0dan buyuk olmali'
        
    )
    _check_selling_price = models.Constraint(
        'CHECK(selling_price >= 0)' ,
        ' fiyat 0dan buyuk olmali'
        
    )

#satis fiyatı beklenen fiyattan %90 asagi olamaz
#selling price 0 olmamamlı 
#selling price < 0* 9expected_price error vermeli

    @api.constrains("expected_price","selling_price")
    def check_valid_selling_price(self):
        for record in self:
            if float_compare(record.selling_price, 0.9 * record.expected_price, precision_digits=2) < 0 and not float_is_zero(record.selling_price, precision_digits=2):
                raise ValidationError("satis fiyatı beklenen fiyattan %90 aşağı olamaz")