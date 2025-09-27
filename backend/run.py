#!/usr/bin/env python3
"""
Galvan AI Authentication System - Backend Runner
"""

import os
import sys
from app import app, db

def create_super_admin():
    """Create super admin user if it doesn't exist"""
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
        print("✅ Super admin created: admin@galvan.com / admin123")
    else:
        print("✅ Super admin already exists")

def init_database():
    """Initialize database tables"""
    with app.app_context():
        db.create_all()
        create_super_admin()
        print("✅ Database initialized successfully")

if __name__ == '__main__':
    print("🚀 Starting Galvan AI Authentication System...")
    print("📧 Make sure to configure email settings in .env for OTP functionality")
    print("🔗 API Documentation: http://localhost:5000")
    print("👤 Super Admin: admin@galvan.com / admin123")
    print("-" * 50)
    
    # Initialize database
    init_database()
    
    # Run the application
    app.run(
        debug=True,
        host='0.0.0.0',
        port=5000,
        use_reloader=True
    )
