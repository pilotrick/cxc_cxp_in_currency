from odoo import models, fields, api, _

class AccountReportCurrencyWizard(models.TransientModel):
    _name = 'account.report.currency.wizard'
    _description = 'Asistente de Reporte de Moneda'

    date_from = fields.Date(string='Fecha Inicio', required=True)
    date_to = fields.Date(string='Fecha Fin', required=True)
    account_type = fields.Selection([
        ('receivable', 'Por Cobrar (CxC)'),
        ('payable', 'Por Pagar (CxP)'),
        ('both', 'Ambos')
    ], string='Tipo de Cuenta', default='both', required=True)
    partner_ids = fields.Many2many('res.partner', string='Empresas')
    target_move = fields.Selection([('posted', 'Solo Asientos Publicados'),
                                    ('all', 'Todos los Asientos')], string='Movimientos Destino', required=True, default='posted')

    def action_print_report(self):
        self.ensure_one()
        data = {
            'ids': self.ids,
            'model': self._name,
            'form': {
                'date_from': self.date_from,
                'date_to': self.date_to,
                'account_type': self.account_type,
                'partner_ids': self.partner_ids.ids,
                'target_move': self.target_move,
            },
        }
        return self.env.ref('account_report_original_currency.action_report_original_currency').report_action(self, data=data)
