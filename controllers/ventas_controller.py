from flask import Blueprint, render_template, request, redirect, url_for, flash
from models.venta import Venta
from models.cliente import Cliente
from models.vehiculo import Vehiculo
from datetime import date

ventas_bp = Blueprint('ventas', __name__)

@ventas_bp.route('/')
def index():
    ventas = Venta.get_all()
    clientes = Cliente.get_all()
    vehiculos = Vehiculo.get_disponibles()
    return render_template('ventas/index.html', ventas=ventas, clientes=clientes,
                           vehiculos=vehiculos, hoy=date.today().isoformat())

@ventas_bp.route('/nueva', methods=['GET', 'POST'])
def nueva():
    clientes = Cliente.get_all()
    vehiculos = Vehiculo.get_disponibles()

    if request.method == 'POST':
        id_cliente = request.form.get('id_cliente')
        id_vehiculo = request.form.get('id_vehiculo')
        fecha_venta = request.form.get('fecha_venta')
        valor = request.form.get('valor')
        notas = request.form.get('notas', '')

        if not all([id_cliente, id_vehiculo, fecha_venta, valor]):
            flash('Todos los campos obligatorios deben completarse.', 'danger')
        else:
            try:
                ok, msg = Venta.create(
                    id_cliente=int(id_cliente),
                    id_vehiculo=int(id_vehiculo),
                    fecha_venta=fecha_venta,
                    valor=float(valor),
                    notas=notas
                )
                flash(msg, 'success' if ok else 'danger')
                if ok:
                    return redirect(url_for('ventas.index'))
            except ValueError:
                flash('Error en los datos ingresados.', 'danger')

    return render_template('ventas/form.html', clientes=clientes, vehiculos=vehiculos,
                           hoy=date.today().isoformat())
