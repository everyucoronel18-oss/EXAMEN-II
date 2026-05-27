from flask import Blueprint
bp_clientes = Blueprint('bp_clientes', __name__, template_folder='../../templates')
from app.blueprints.clientes import routes
