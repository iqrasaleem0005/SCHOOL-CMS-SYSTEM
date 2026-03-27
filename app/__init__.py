import sys
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from app.config import config
from app.utils.resource_path import get_resource_path

import threading

def schedule_daily_backup(app):
    def job():
        with app.app_context():
            from app.utils.db_utils import auto_backup_if_needed
            auto_backup_if_needed()
        timer = threading.Timer(86400, job)
        timer.daemon = True
        timer.start()

    first_timer = threading.Timer(3600, job)
    first_timer.daemon = True
    first_timer.start()

db = SQLAlchemy()

def create_app():
    env = 'production' if getattr(sys, 'frozen', False) else 'development'
    
    template_folder = get_resource_path('frontend/templates')
    static_folder = get_resource_path('frontend/static')
    
    app = Flask(__name__, 
                template_folder=template_folder,
                static_folder=static_folder)
    
    app.config.from_object(config[env])
    db.init_app(app)
    
    # Register blueprints
    from app.routes import register_blueprints
    register_blueprints(app)
    from app.routes.reports import reports_bp
    app.register_blueprint(reports_bp)
    
    # Schedule automated background backups
    schedule_daily_backup(app)
    
    @app.route('/')
    def index():
        from flask import render_template
        return render_template('dashboard.html')

    @app.route('/<path:path>')
    def catch_all(path):
        from flask import render_template
        import os
        from app.utils.resource_path import get_resource_path
        
        # Security to prevent directory traversal
        safe_path = os.path.basename(path)
        template_dir = get_resource_path('frontend/templates')
        
        # Serve requested HTML if it exists, otherwise fallback to dashboard
        if os.path.exists(os.path.join(template_dir, safe_path)):
            return render_template(safe_path)
            
        return render_template('dashboard.html')
    with app.app_context():
        # Temporary auto-create for dev
        db.create_all()

    return app
