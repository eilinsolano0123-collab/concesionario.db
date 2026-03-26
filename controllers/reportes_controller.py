from flask import Blueprint, render_template
from models.vehiculo import Vehiculo
from models.venta import Venta

reportes_bp = Blueprint('reportes', __name__)

@reportes_bp.route('/')
def index():
    disponibles = Vehiculo.get_all(estado='disponible')
    vendidos = Vehiculo.get_all(estado='vendido')
    historial = Venta.get_all()
    total_ingresos = Venta.get_total_ingresos()
    ventas_por_mes = Venta.get_ventas_por_mes()

    return render_template('reportes/index.html',
                           disponibles=disponibles,
                           vendidos=vendidos,
                           historial=historial,
                           total_ingresos=total_ingresos,
                           ventas_por_mes=ventas_por_mes)
