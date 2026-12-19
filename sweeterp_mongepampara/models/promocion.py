from odoo import models, fields, api
from odoo.exceptions import ValidationError


class Promocion(models.Model):
    _name = 'sweeterp.promocion'
    _description = 'Promociones de chocolatería'
    _rec_name = 'nombre'

    nombre = fields.Char(string='Nombre', required=True)

    producto_id = fields.Many2one(
        'sweeterp.producto',
        string='Producto',
        required=True
    )

    descuento = fields.Float(string='Descuento (%)', required=True)

    fecha_inicio = fields.Date(string='Fecha de inicio')
    fecha_fin = fields.Date(string='Fecha de fin')
    activa = fields.Boolean(string='Activa', default=True)

    precio_final = fields.Float(
        string='Precio con descuento',
        compute='_calcular_precio_final',
        store=True
    )

    @api.depends('producto_id.precio', 'descuento')
    def _calcular_precio_final(self):
        for promocion in self:
            promocion.precio_final = (
                promocion.producto_id.precio *
                (1 - promocion.descuento / 100)
            )

    @api.constrains('descuento', 'fecha_inicio', 'fecha_fin')
    def _validar_promocion(self):
        for promocion in self:
            if promocion.descuento < 0 or promocion.descuento > 100:
                raise ValidationError(
                    'El descuento debe estar entre 0 y 100.'
                )

            if promocion.fecha_inicio and promocion.fecha_fin:
                if promocion.fecha_fin < promocion.fecha_inicio:
                    raise ValidationError(
                        'La fecha de fin no puede ser anterior a la de inicio.'
                    )