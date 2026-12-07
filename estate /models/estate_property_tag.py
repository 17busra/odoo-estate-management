from odoo import fields, models

class EstatePropertyTag(models.Model):
    _name = "estate.property.tag"
    _description = "Gayrimenkul Tag Tablosu"


    name = fields.Char(required=True)
    color = fields.Integer("Color")

_unique_type_name = models.Constraint(
    'UNIQUE(name)'
    'gayrimenkul tipi tek düze olmalıdır'
)