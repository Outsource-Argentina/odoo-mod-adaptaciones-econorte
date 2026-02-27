{
    'name': 'Activo en Transporte y Chasis',
    'version': '17.0.1.0.0',
    'category': 'Inventory/Logistics',
    'summary': 'Agrega el campo Activo a Transporte y Chasis',
    'description': """
Agrega el campo booleano 'Activo' (active) a:
- transport.transport
- transport.patent

Permite archivar/desarchivar registros sin perder histórico
y filtrar solo activos en transferencias.
""",
    'author': 'OutSourcearg',
    'depends': [
        'stock',
        'stock_scale_control',   
    ],
    'data': [
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}