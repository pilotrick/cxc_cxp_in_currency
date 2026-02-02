{
    'name': 'Reporte de Cuentas en Moneda Original',
    'version': '17.0.1.0.0',
    'category': 'Accounting/Reporting',
    'summary': 'Reporte de CxC y CxP en Moneda Original',
    'description': """
        Este módulo proporciona un reporte para Cuentas por Cobrar (CxC) y Cuentas por Pagar (CxP)
        mostrando los montos en la moneda original de la factura.
    """,
    'author': 'Jules',
    'depends': ['account'],
    'data': [
        'security/ir.model.access.csv',
        'views/wizard_view.xml',
        'report/report_definition.xml',
        'report/report_template.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
