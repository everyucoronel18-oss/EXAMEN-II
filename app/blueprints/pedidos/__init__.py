from flask import Blueprint
bp_pedidos = Blueprint('bp_pedidos', __name__, template_folder='../../templates')
from app.blueprints.pedidos import routes
