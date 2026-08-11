import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Base configuration"""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    
    # Firebase Configuration
    FIREBASE_CREDENTIALS_PATH = os.environ.get('FIREBASE_CREDENTIALS_PATH') or 'firebase-credentials.json'
    FIREBASE_STORAGE_BUCKET = os.environ.get('FIREBASE_STORAGE_BUCKET')
    
    # Application Settings
    MAX_CONTENT_LENGTH = 50 * 1024 * 1024  # 50MB max file size
    UPLOAD_FOLDER = 'uploads'
    ALLOWED_EXTENSIONS = {'pdf'}
    
    # XP and Leveling Configuration
    XP_PER_LESSON = 50
    XP_PER_KNOWLEDGE_CHECK = 25
    XP_PER_MODULE_COMPLETE = 200
    XP_DAILY_LOGIN = 10
    XP_DAILY_CHALLENGE = 50
    XP_WEEKLY_CHALLENGE = 100
    XP_PERFECT_KNOWLEDGE_CHECK = 50
    XP_PERFECT_POST_TEST = 300
    
    # Rank System (4 ranks based on 4-lesson curriculum)
    # 0-49 XP: Beginner, 50-99 XP: Learner, 100-149 XP: Achiever, 150+ XP: Math Master
    RANK_XP_REQUIREMENTS = {
        'Beginner': 0,
        'Learner': 50,
        'Achiever': 100,
        'Math Master': 150
    }
    
    # Rank order for progression
    RANK_ORDER = ['Beginner', 'Learner', 'Achiever', 'Math Master']
    
    # Leaderboard Settings
    LEADERBOARD_TOP_COUNT = 10
    WEEKLY_RESET_DAY = 0  # Monday
    
    # Knowledge Check Settings
    KNOWLEDGE_CHECK_PASS_PERCENTAGE = 60
    KNOWLEDGE_CHECK_QUESTIONS_COUNT = 3
    
    # Test Settings
    PRE_TEST_PASS_PERCENTAGE = 60
    POST_TEST_PASS_PERCENTAGE = 70

class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    TESTING = False

class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    TESTING = False

    @classmethod
    def init_app(cls, app):
        Config.init_app(app) if hasattr(Config, 'init_app') else None
        # Warn loudly if the default dev secret key slips into production
        if app.config['SECRET_KEY'] == 'dev-secret-key-change-in-production':
            import warnings
            warnings.warn(
                "SECRET_KEY is using the insecure default. "
                "Set the SECRET_KEY environment variable in Railway.",
                stacklevel=2,
            )

class TestingConfig(Config):
    """Testing configuration"""
    DEBUG = True
    TESTING = True

config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}
