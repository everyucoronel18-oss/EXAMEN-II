from flask import render_template, request, redirect, url_for, flash
from app.blueprints.clientes import bp_clientes
from app import db
from app.models import Cliente

@bp_clientes.route('/')
def listar():
    clientes = Cliente.query.all()
    return render_template('clientes/listar.html', clientes=clientes)

@bp_clientes.route('/nuevo', methods=['GET', 'POST'])
def crear():
    if request.method == 'POST':
        nombre   = request.form['nombre'].strip()
        telefono = request.form['telefono'].strip()
        c = Cliente(nombre=nombre, telefono=telefono)
        db.session.add(c)
        db.session.commit()
        flash('Cliente creado correctamente.', 'success')
        return redirect(url_for('bp_clientes.listar'))
    return render_template('clientes/formulario.html', cliente=None)

@bp_clientes.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    c = Cliente.query.get_or_404(id)
    if request.method == 'POST':
        c.nombre   = request.form['nombre'].strip()
        c.telefono = request.form['telefono'].strip()
        db.session.commit()
        flash('Cliente actualizado.', 'success')
        return redirect(url_for('bp_clientes.listar'))
    return render_template('clientes/formulario.html', cliente=c)

@bp_clientes.route('/eliminar/<int:id>', methods=['POST'])
def eliminar(id):
    c = Cliente.query.get_or_404(id)
    db.session.delete(c)
    db.session.commit()
    flash('Cliente eliminado.', 'danger')
    return redirect(url_for('bp_clientes.listar'))
