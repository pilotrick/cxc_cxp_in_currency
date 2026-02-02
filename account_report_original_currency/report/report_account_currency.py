from odoo import models, api, _

class ReportAccountCurrency(models.AbstractModel):
    _name = 'report.account_report_original_currency.report_currency_template'
    _description = 'Reporte de Cuentas en Moneda Original'

    @api.model
    def _get_report_values(self, docids, data=None):
        if not data.get('form'):
            raise UserError(_("Form content is missing, this report cannot be printed."))

        form = data['form']
        date_from = form.get('date_from')
        date_to = form.get('date_to')
        account_type = form.get('account_type')
        partner_ids = form.get('partner_ids')
        target_move = form.get('target_move')

        domain = [
            ('date', '>=', date_from),
            ('date', '<=', date_to),
            ('display_type', 'not in', ('line_section', 'line_note')),
        ]

        if target_move == 'posted':
            domain.append(('parent_state', '=', 'posted'))

        if account_type == 'receivable':
            domain.append(('account_id.account_type', '=', 'asset_receivable'))
        elif account_type == 'payable':
            domain.append(('account_id.account_type', '=', 'liability_payable'))
        else:
            domain.append(('account_id.account_type', 'in', ('asset_receivable', 'liability_payable')))

        if partner_ids:
            domain.append(('partner_id', 'in', partner_ids))

        # We want to see open amounts or all amounts depending on what is needed.
        # User asked for "cxc y cxp... el monto en la moneda facturada".
        # Usually this implies open invoices, but sometimes history.
        # Let's assume they want to see the lines that make up the balance or activity.
        # Given "reporte de cxc y cxp" often means "Aging" or "Statement", but here just "report".
        # Let's list the move lines.

        move_lines = self.env['account.move.line'].search(domain, order="date asc, move_name asc")

        # Group by Partner then Currency
        grouped_data = {}
        for line in move_lines:
            partner = line.partner_id
            if not partner:
                continue

            currency = line.currency_id or line.company_currency_id

            if partner not in grouped_data:
                grouped_data[partner] = {}

            if currency not in grouped_data[partner]:
                grouped_data[partner][currency] = []

            grouped_data[partner][currency].append(line)

        return {
            'doc_ids': docids,
            'doc_model': 'account.report.currency.wizard',
            'data': data,
            'grouped_data': grouped_data,
            'date_from': date_from,
            'date_to': date_to,
        }
