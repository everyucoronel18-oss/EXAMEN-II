from flask import Blueprint
bp_productos = Blueprint('bp_productos', __name__, template_folder='../../templates')
from app.blueprints.productos import routes
