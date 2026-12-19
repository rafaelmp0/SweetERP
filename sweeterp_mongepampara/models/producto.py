from odoo import models, fields


class Producto(models.Model):
    _name = 'sweeterp.producto'
    _description = 'Producto de chocolatería'
    _rec_name = 'nombre'

    nombre = fields.Char(string='Nombre', required=True)
    precio = fields.Float(string='Precio', required=True)
    stock = fields.Integer(string='Stock', default=0)
    disponible = fields.Boolean(string='Disponible', default=True)

    fecha_creacion = fields.Date(
        string='Fecha de creación',
        default=fields.Date.today
    )

    categoria_id = fields.Many2one(
        'sweeterp.categoria',
        string='Categoría',
        required=True
    )

    ingrediente_ids = fields.Many2many(
        'sweeterp.ingrediente',
        string='Ingredientes'
    )