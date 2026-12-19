from odoo import models, fields


class Pedido(models.Model):
    _name = 'sweeterp.pedido'
    _description = 'Pedido de chocolatería'
    _rec_name = 'referencia'

    referencia = fields.Char(string='Referencia', required=True)

    fecha = fields.Date(
        string='Fecha',
        default=fields.Date.today
    )

    producto_id = fields.Many2one(
        'sweeterp.producto',
        string='Producto',
        required=True
    )

    estado = fields.Selection([
        ('borrador', 'Borrador'),
        ('confirmado', 'Confirmado'),
        ('preparado', 'Preparado'),
        ('entregado', 'Entregado')
    ], string='Estado', default='borrador', required=True)

    def confirmar_pedido(self):
        for pedido in self:
            if pedido.estado == 'borrador':
                pedido.estado = 'confirmado'

    def preparar_pedido(self):
        for pedido in self:
            if pedido.estado == 'confirmado':
                pedido.estado = 'preparado'

    def marcar_entregado(self):
        for pedido in self:
            if pedido.estado == 'preparado':
                pedido.estado = 'entregado'