# TechBol - Sistema de Inventario y Ventas

## Estructura del Proyecto
```
techbol/
├── app/
│   ├── __init__.py          ← Application Factory (create_app)
│   ├── models.py            ← Modelos: Cliente, Producto, Pedido
│   ├── blueprints/
│   │   ├── clientes/        ← Blueprint bp_clientes  → /clientes
│   │   ├── productos/       ← Blueprint bp_productos → /productos
│   │   └── pedidos/         ← Blueprint bp_pedidos   → /pedidos
│   └── templates/
│       ├── base.html        ← Plantilla base Bootstrap
│       ├── clientes/        ← listar.html, formulario.html
│       ├── productos/       ← listar.html, formulario.html
│       └── pedidos/         ← listar.html, formulario.html
├── migrations/              ← Flask-Migrate
├── config.py                ← Configuración SQLite
├── run.py                   ← Punto de entrada
└── requirements.txt
```

## Pasos para ejecutar

### 1. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 2. Inicializar migraciones (solo la primera vez)
```bash
flask --app run db init
flask --app run db migrate -m "Migracion inicial"
flask --app run db upgrade
```

### 3. Ejecutar la aplicación
```bash
python run.py
```

### 4. Abrir en el navegador
```
http://127.0.0.1:5000
```

## Módulos disponibles
- `/productos` → CRUD completo de productos
- `/clientes`  → CRUD completo de clientes
- `/pedidos`   → Crear y eliminar pedidos (descuenta stock automáticamente)
