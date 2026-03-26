from flask import Blueprint, render_template, request, redirect, url_for, flash
from models.vehiculo import Vehiculo

vehiculos_bp = Blueprint('vehiculos', __name__)

@vehiculos_bp.route('/')
def index():
    marca = request.args.get('marca', '')
    modelo = request.args.get('modelo', '')
    precio_min = request.args.get('precio_min', '')
    precio_max = request.args.get('precio_max', '')
    estado = request.args.get('estado', '')

    vehiculos = Vehiculo.get_all(
        marca=marca or None,
        modelo=modelo or None,
        precio_min=float(precio_min) if precio_min else None,
        precio_max=float(precio_max) if precio_max else None,
        estado=estado or None
    )
    marcas = Vehiculo.get_marcas()
    return render_template('vehiculos/index.html', vehiculos=vehiculos, marcas=marcas,
                           filtros={'marca': marca, 'modelo': modelo,
                                    'precio_min': precio_min, 'precio_max': precio_max,
                                    'estado': estado})

@vehiculos_bp.route('/nuevo', methods=['GET', 'POST'])
def nuevo():
    if request.method == 'POST':
        try:
            Vehiculo.create(
                marca=request.form['marca'].strip(),
                modelo=request.form['modelo'].strip(),
                precio=float(request.form['precio']),
                cilindraje=int(request.form['cilindraje']),
                color=request.form.get('color', '').strip(),
                año=int(request.form.get('año', 2024)),
                estado=request.form.get('estado', 'disponible')
            )
            flash('Motocicleta registrada exitosamente.', 'success')
            return redirect(url_for('vehiculos.index'))
        except ValueError as e:
            flash('Error en los datos ingresados. Verifique precio y cilindraje.', 'danger')
    return render_template('vehiculos/form.html', vehiculo=None, accion='Registrar')

@vehiculos_bp.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    vehiculo = Vehiculo.get_by_id(id)
    if not vehiculo:
        flash('Vehículo no encontrado.', 'danger')
        return redirect(url_for('vehiculos.index'))

    if request.method == 'POST':
        try:
            Vehiculo.update(
                id=id,
                marca=request.form['marca'].strip(),
                modelo=request.form['modelo'].strip(),
                precio=float(request.form['precio']),
                cilindraje=int(request.form['cilindraje']),
                color=request.form.get('color', '').strip(),
                año=int(request.form.get('año', 2024)),
                estado=request.form['estado']
            )
            flash('Motocicleta actualizada exitosamente.', 'success')
            return redirect(url_for('vehiculos.index'))
        except ValueError:
            flash('Error en los datos ingresados.', 'danger')
    return render_template('vehiculos/form.html', vehiculo=vehiculo, accion='Actualizar')

@vehiculos_bp.route('/eliminar/<int:id>', methods=['POST'])
def eliminar(id):
    resultado = Vehiculo.delete(id)
    if resultado:
        flash('Motocicleta eliminada exitosamente.', 'success')
    else:
        flash('No se puede eliminar: el vehículo tiene ventas asociadas.', 'danger')
    return redirect(url_for('vehiculos.index'))
