from flask import render_template, request, redirect, url_for, flash
from app.blueprints.productos import bp_productos
from app import db
from app.models import Producto

@bp_productos.route('/')
def listar():
    productos = Producto.query.all()
    return render_template('productos/listar.html', productos=productos)

@bp_productos.route('/nuevo', methods=['GET', 'POST'])
def crear():
    if request.method == 'POST':
        nombre = request.form['nombre'].strip()
        precio = float(request.form['precio'])
        stock  = int(request.form['stock'])
        p = Producto(nombre=nombre, precio=precio, stock=stock)
        db.session.add(p)
        db.session.commit()
        flash('Producto creado correctamente.', 'success')
        return redirect(url_for('bp_productos.listar'))
    return render_template('productos/formulario.html', producto=None)

@bp_productos.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    p = Producto.query.get_or_404(id)
    if request.method == 'POST':
        p.nombre = request.form['nombre'].strip()
        p.precio = float(request.form['precio'])
        p.stock  = int(request.form['stock'])
        db.session.commit()
        flash('Producto actualizado.', 'success')
        return redirect(url_for('bp_productos.listar'))
    return render_template('productos/formulario.html', producto=p)

@bp_productos.route('/eliminar/<int:id>', methods=['POST'])
def eliminar(id):
    p = Producto.query.get_or_404(id)
    db.session.delete(p)
    db.session.commit()
    flash('Producto eliminado.', 'danger')
    return redirect(url_for('bp_productos.listar'))
