from flask import render_template, request, redirect, url_for, flash
from app.blueprints.pedidos import bp_pedidos
from app import db
from app.models import Pedido, Cliente, Producto
from datetime import datetime

@bp_pedidos.route('/')
def listar():
    pedidos = Pedido.query.order_by(Pedido.fecha.desc()).all()
    return render_template('pedidos/listar.html', pedidos=pedidos)

@bp_pedidos.route('/nuevo', methods=['GET', 'POST'])
def crear():
    clientes  = Cliente.query.all()
    productos = Producto.query.filter(Producto.stock > 0).all()
    if request.method == 'POST':
        cliente_id  = int(request.form['cliente_id'])
        producto_id = int(request.form['producto_id'])
        cantidad    = int(request.form['cantidad'])
        producto = Producto.query.get(producto_id)
        if producto.stock < cantidad:
            flash(f'Stock insuficiente. Disponible: {producto.stock}', 'danger')
            return render_template('pedidos/formulario.html', clientes=clientes, productos=productos, pedido=None)
        monto = producto.precio * cantidad
        ped = Pedido(cliente_id=cliente_id, producto_id=producto_id,
                     monto=monto, fecha=datetime.utcnow())
        producto.stock -= cantidad
        db.session.add(ped)
        db.session.commit()
        flash('Pedido registrado correctamente.', 'success')
        return redirect(url_for('bp_pedidos.listar'))
    return render_template('pedidos/formulario.html', clientes=clientes, productos=productos, pedido=None)

@bp_pedidos.route('/eliminar/<int:id>', methods=['POST'])
def eliminar(id):
    ped = Pedido.query.get_or_404(id)
    db.session.delete(ped)
    db.session.commit()
    flash('Pedido eliminado.', 'danger')
    return redirect(url_for('bp_pedidos.listar'))
