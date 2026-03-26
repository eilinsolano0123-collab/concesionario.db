from flask import Blueprint, render_template
from models.vehiculo import Vehiculo
from models.cliente import Cliente
from models.venta import Venta

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    stats = {
        'total_vehiculos': len(Vehiculo.get_all()),
        'disponibles': len(Vehiculo.get_disponibles()),
        'vendidos': len(Vehiculo.get_all(estado='vendido')),
        'total_clientes': Cliente.get_count(),
        'total_ventas': Venta.get_count(),
        'total_ingresos': Venta.get_total_ingresos(),
    }
    ventas_recientes = Venta.get_all()[:5]
    return render_template('index.html', stats=stats, ventas_recientes=ventas_recientes)
