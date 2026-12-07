from odoo import fields, models

class EstatePropertyType(models.Model):
    _name="estate.property.type"
    _description="Gayrimenkul Tipi Tablosu"

    name = fields.Char()

