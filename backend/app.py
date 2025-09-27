from flask import Flask
from flask_restx import Api
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_mail import Mail
from flask_jwt_extended import JWTManager
from flask_cors import CORS
import os
from datetime import timedelta
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Initialize Flask app
app = Flask(__name__)

# Configuration
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'your-secret-key-here')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///galvan_auth.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['JWT_SECRET_KEY'] = os.environ.get('JWT_SECRET_KEY', 'jwt-secret-string')
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(hours=1)
app.config['JWT_REFRESH_TOKEN_EXPIRES'] = timedelta(days=30)

# Email configuration
app.config['MAIL_SERVER'] = os.environ.get('MAIL_SERVER', 'smtp.gmail.com')
app.config['MAIL_PORT'] = int(os.environ.get('MAIL_PORT', 587))
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = os.environ.get('MAIL_USERNAME')
app.config['MAIL_PASSWORD'] = os.environ.get('MAIL_PASSWORD')

# Debug email configuration
print(f"MAIL_SERVER: {app.config['MAIL_SERVER']}")
print(f"MAIL_USERNAME: {app.config['MAIL_USERNAME']}")
print(f"MAIL_PASSWORD: {'*' * len(app.config['MAIL_PASSWORD']) if app.config['MAIL_PASSWORD'] else 'None'}")

# Initialize extensions
db = SQLAlchemy(app)
migrate = Migrate(app, db)
jwt = JWTManager(app)

# Initialize Flask-Mail only if email is configured
mail_username = app.config.get('MAIL_USERNAME')
if mail_username:
    mail = Mail(app)
    print("Flask-Mail initialized with email configuration")
else:
    mail = None
    print("Flask-Mail not initialized - no email configuration")

CORS(app, origins=['http://localhost:3000'], supports_credentials=True)

# Initialize API
api = Api(app, 
          title='Galvan AI Authentication API',
          description='Authentication system with role-based access control',
          version='1.0')

# Import and register namespaces
from auth.routes import auth_ns
from admin.routes import admin_ns

api.add_namespace(auth_ns, path='/api/auth')
api.add_namespace(admin_ns, path='/api/admin')

# Create database tables
def create_tables():
    with app.app_context():
        db.create_all()
        
        # Create super admin if not exists
        from auth.models import User
        super_admin = User.query.filter_by(email='admin@galvan.com').first()
        if not super_admin:
            super_admin = User(
                email='admin@galvan.com',
                first_name='Super',
                last_name='Admin',
                mobile_number='+1234567890',
                role='super_admin',
                is_verified=True
            )
            super_admin.set_password('admin123')
            db.session.add(super_admin)
            db.session.commit()
            print("Super admin created: admin@galvan.com / admin123")

if __name__ == '__main__':
    create_tables()
    app.run(debug=True, host='0.0.0.0', port=5000)
