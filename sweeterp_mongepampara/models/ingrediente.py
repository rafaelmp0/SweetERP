from odoo import models, fields


class Ingrediente(models.Model):
    _name = 'sweeterp.ingrediente'
    _description = 'Ingrediente'
    _rec_name = 'nombre'

    nombre = fields.Char(string='Nombre', required=True)
    coste_kg = fields.Float(string='Coste por kg')
    alergenico = fields.Boolean(string='Alergénico', default=False)