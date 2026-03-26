from flask import Blueprint, render_template
from models.vehiculo import Vehiculo
from models.cliente import Cliente
from models.venta import Venta

portafolio_bp = Blueprint('portafolio', __name__)

@portafolio_bp.route('/')
def index():
    total_motos      = len(Vehiculo.get_all())
    motos_disponibles = len(Vehiculo.get_disponibles())
    motos_vendidas   = len(Vehiculo.get_all(estado='vendido'))
    total_clientes   = Cliente.get_count()
    total_ventas     = Venta.get_count()
    ingresos_totales = Venta.get_total_ingresos()

    # Ganancia = suma de ventas realizadas menos costo base de las motos aún disponibles
    # La lógica es simple: cada venta genera ganancia (el valor cobrado).
    # Motos nuevas registradas = inventario disponible = capital inmovilizado.
    costo_inventario = Vehiculo.get_costo_inventario()
    ganancia_neta    = ingresos_totales - costo_inventario

    ventas_recientes = Venta.get_all()[:8]
    ventas_por_mes   = Venta.get_ventas_por_mes()

    return render_template('portafolio/index.html',
        total_motos=total_motos,
        motos_disponibles=motos_disponibles,
        motos_vendidas=motos_vendidas,
        total_clientes=total_clientes,
        total_ventas=total_ventas,
        ingresos_totales=ingresos_totales,
        costo_inventario=costo_inventario,
        ganancia_neta=ganancia_neta,
        ventas_recientes=ventas_recientes,
        ventas_por_mes=ventas_por_mes,
    )
