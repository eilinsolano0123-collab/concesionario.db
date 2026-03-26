from flask import Blueprint, render_template, request, redirect, url_for, flash
from models.cliente import Cliente

clientes_bp = Blueprint('clientes', __name__)

@clientes_bp.route('/')
def index():
    nombre = request.args.get('nombre', '')
    documento = request.args.get('documento', '')
    telefono = request.args.get('telefono', '')

    clientes = Cliente.get_all(
        nombre=nombre or None,
        documento=documento or None,
        telefono=telefono or None
    )
    return render_template('clientes/index.html', clientes=clientes,
                           filtros={'nombre': nombre, 'documento': documento, 'telefono': telefono})

@clientes_bp.route('/nuevo', methods=['GET', 'POST'])
def nuevo():
    if request.method == 'POST':
        ok, msg = Cliente.create(
            nombre=request.form['nombre'].strip(),
            documento=request.form['documento'].strip(),
            telefono=request.form['telefono'].strip(),
            email=request.form.get('email', '').strip(),
            direccion=request.form.get('direccion', '').strip()
        )
        flash(msg, 'success' if ok else 'danger')
        if ok:
            return redirect(url_for('clientes.index'))
    return render_template('clientes/form.html', cliente=None, accion='Registrar')

@clientes_bp.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    cliente = Cliente.get_by_id(id)
    if not cliente:
        flash('Cliente no encontrado.', 'danger')
        return redirect(url_for('clientes.index'))

    if request.method == 'POST':
        ok, msg = Cliente.update(
            id=id,
            nombre=request.form['nombre'].strip(),
            documento=request.form['documento'].strip(),
            telefono=request.form['telefono'].strip(),
            email=request.form.get('email', '').strip(),
            direccion=request.form.get('direccion', '').strip()
        )
        flash(msg, 'success' if ok else 'danger')
        if ok:
            return redirect(url_for('clientes.index'))
    return render_template('clientes/form.html', cliente=cliente, accion='Actualizar')

@clientes_bp.route('/eliminar/<int:id>', methods=['POST'])
def eliminar(id):
    resultado = Cliente.delete(id)
    if resultado:
        flash('Cliente eliminado exitosamente.', 'success')
    else:
        flash('No se puede eliminar: el cliente tiene ventas asociadas.', 'danger')
    return redirect(url_for('clientes.index'))
