import os
from flask import Flask, render_template, redirect, url_for, flash
from flask_cors import CORS
from config import config

def create_app(config_name=None):
    """Application factory"""
    app = Flask(__name__)

    # Resolve config: explicit arg > FLASK_ENV env var > default 'development'
    if config_name is None:
        config_name = os.getenv('FLASK_ENV', 'development')
    if config_name not in config:
        config_name = 'development'

    # Load configuration
    app.config.from_object(config[config_name])

    # Call init_app hook if the config class defines one
    cfg_obj = config[config_name]
    if hasattr(cfg_obj, 'init_app'):
        cfg_obj.init_app(app)
    
    # Enable CORS
    CORS(app)
    
    # Initialize Firebase/Firestore connection
    try:
        from services.firestore import firestore_service
        app.logger.info("✓ Firebase/Firestore initialized successfully")
    except FileNotFoundError as e:
        app.logger.error(f"✗ Firebase credentials not found: {e}")
        app.logger.error("Please follow the setup guide in firebase_setup.md")
    except Exception as e:
        app.logger.error(f"✗ Failed to initialize Firebase: {e}")
        app.logger.error("Check your Firebase configuration")
    
    # Ensure upload folder exists
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    
    # Register blueprints
    from auth.routes import auth_bp
    from dashboard.routes import dashboard_bp
    from modules.routes import modules_bp
    from lessons.routes import lessons_bp
    from quizzes.routes import quizzes_bp
    from leaderboard.routes import leaderboard_bp
    from badges.routes import badges_bp
    from progress.routes import progress_bp
    from admin.routes import admin_bp
    from announcements.routes import announcements_bp
    from user.routes import user_bp
    
    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(dashboard_bp, url_prefix='/dashboard')
    app.register_blueprint(modules_bp, url_prefix='/modules')
    app.register_blueprint(lessons_bp, url_prefix='/lessons')
    app.register_blueprint(quizzes_bp, url_prefix='/quizzes')
    app.register_blueprint(leaderboard_bp, url_prefix='/leaderboard')
    app.register_blueprint(badges_bp, url_prefix='/badges')
    app.register_blueprint(progress_bp, url_prefix='/progress')
    app.register_blueprint(admin_bp, url_prefix='/admin')
    app.register_blueprint(announcements_bp, url_prefix='/announcements')
    app.register_blueprint(user_bp, url_prefix='/user')
    
    # Index route
    @app.route('/')
    def index():
        return redirect(url_for('auth.login'))
    
    # Error handlers
    @app.errorhandler(404)
    def not_found(error):
        return render_template('errors/404.html'), 404
    
    @app.errorhandler(500)
    def internal_error(error):
        return render_template('errors/500.html'), 500
    
    return app

# Module-level app instance so `flask run` and gunicorn's `app:app` both work.
# create_app() reads FLASK_ENV automatically (defaults to 'development' locally).
app = create_app()

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('FLASK_ENV', 'development') == 'development'
    app.run(host='0.0.0.0', port=port, debug=debug)


