import os
from flask import Flask
from database import init_db
from controllers.vehiculos_controller import vehiculos_bp
from controllers.clientes_controller import clientes_bp
from controllers.ventas_controller import ventas_bp
from controllers.reportes_controller import reportes_bp
from controllers.main_controller import main_bp
from controllers.portafolio_controller import portafolio_bp

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'concesionario_secret_2024')

app.register_blueprint(main_bp)
app.register_blueprint(vehiculos_bp,  url_prefix='/vehiculos')
app.register_blueprint(clientes_bp,   url_prefix='/clientes')
app.register_blueprint(ventas_bp,     url_prefix='/ventas')
app.register_blueprint(reportes_bp,   url_prefix='/reportes')
app.register_blueprint(portafolio_bp, url_prefix='/portafolio')

if __name__ == '__main__':
    init_db()
    port  = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_ENV', 'development') != 'production'
    app.run(host='0.0.0.0', port=port, debug=debug)
