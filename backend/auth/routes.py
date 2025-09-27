from flask import request, current_app
from flask_restx import Namespace, Resource, fields
from flask_jwt_extended import create_access_token, create_refresh_token, jwt_required, get_jwt_identity, get_jwt
from flask_mail import Message
from datetime import datetime, timedelta
import os
import uuid
from werkzeug.utils import secure_filename

from app import db, mail
from auth.models import User, OTP

auth_ns = Namespace('auth', description='Authentication operations')

# Request/Response models
register_model = auth_ns.model('Register', {
    'first_name': fields.String(required=True, description='First name'),
    'last_name': fields.String(required=True, description='Last name'),
    'email': fields.String(required=True, description='Email address'),
    'password': fields.String(required=True, description='Password'),
    'mobile_number': fields.String(required=True, description='Mobile number')
})

login_model = auth_ns.model('Login', {
    'email': fields.String(required=True, description='Email address'),
    'password': fields.String(required=True, description='Password')
})

otp_verify_model = auth_ns.model('OTPVerify', {
    'email': fields.String(required=True, description='Email address'),
    'otp': fields.String(required=True, description='OTP code')
})

token_response_model = auth_ns.model('TokenResponse', {
    'access_token': fields.String(description='JWT access token'),
    'refresh_token': fields.String(description='JWT refresh token'),
    'user': fields.Raw(description='User information')
})

@auth_ns.route('/register')
class Register(Resource):
    @auth_ns.expect(register_model)
    @auth_ns.marshal_with(auth_ns.model('RegisterResponse', {
        'message': fields.String,
        'user_id': fields.Integer
    }))
    def post(self):
        """Register a new user"""
        data = request.get_json()
        
        # Check if user already exists
        if User.query.filter_by(email=data['email']).first():
            return {'message': 'User with this email already exists'}, 400
        
        # Create new user
        user = User(
            email=data['email'],
            first_name=data['first_name'],
            last_name=data['last_name'],
            mobile_number=data['mobile_number'],
            role='user'
        )
        user.set_password(data['password'])
        
        db.session.add(user)
        db.session.commit()
        
        # Generate and send OTP
        otp_code = OTP.generate_otp()
        otp = OTP(
            user_id=user.id,
            otp_code=otp_code,
            purpose='registration',
            expires_at=datetime.utcnow() + timedelta(minutes=10)
        )
        db.session.add(otp)
        db.session.commit()
        
        # Send OTP email
        email_sent = False
        try:
            # Check if email is properly configured and mail is initialized
            mail_username = current_app.config.get('MAIL_USERNAME')
            if not mail_username or not mail:
                print("Email not configured or Flask-Mail not initialized, skipping email")
                email_sent = False
            else:
                msg = Message(
                    subject='Email Verification - Galvan AI',
                    sender=mail_username,
                    recipients=[user.email]
                )
                msg.body = f"""
                Hello {user.first_name},
                
                Thank you for registering with Galvan AI. Please use the following OTP to verify your email:
                
                OTP: {otp_code}
                
                This OTP will expire in 10 minutes.
                
                Best regards,
                Galvan AI Team
                """
                mail.send(msg)
                email_sent = True
        except Exception as e:
            print(f"Email sending failed: {e}")
            email_sent = False
        
        if email_sent:
            return {
                'message': 'Registration successful. Please check your email for OTP verification.',
                'user_id': user.id
            }, 201
        else:
            return {
                'message': 'Registration successful but email could not be sent. For testing, use this OTP: ' + otp_code,
                'user_id': user.id,
                'otp': otp_code  # Include OTP in response for testing
            }, 201

@auth_ns.route('/verify-otp')
class VerifyOTP(Resource):
    @auth_ns.expect(otp_verify_model)
    @auth_ns.marshal_with(auth_ns.model('OTPResponse', {
        'message': fields.String,
        'access_token': fields.String,
        'refresh_token': fields.String,
        'user': fields.Raw
    }))
    def post(self):
        """Verify OTP and complete registration"""
        data = request.get_json()
        
        user = User.query.filter_by(email=data['email']).first()
        if not user:
            return {'message': 'User not found'}, 404
        
        if user.is_verified:
            return {'message': 'User already verified'}, 400
        
        # Find valid OTP
        otp = OTP.query.filter_by(
            user_id=user.id,
            otp_code=data['otp'],
            purpose='registration',
            is_used=False
        ).first()
        
        if not otp or otp.is_expired():
            return {'message': 'Invalid or expired OTP'}, 400
        
        # Mark OTP as used and verify user
        otp.is_used = True
        user.is_verified = True
        db.session.commit()
        
        # Generate tokens
        access_token = create_access_token(identity=user.id)
        refresh_token = create_refresh_token(identity=user.id)
        
        return {
            'message': 'Email verified successfully',
            'access_token': access_token,
            'refresh_token': refresh_token,
            'user': user.to_dict()
        }, 200

@auth_ns.route('/login')
class Login(Resource):
    @auth_ns.expect(login_model)
    @auth_ns.marshal_with(token_response_model)
    def post(self):
        """Login user"""
        data = request.get_json()
        
        user = User.query.filter_by(email=data['email']).first()
        if not user or not user.check_password(data['password']):
            return {'message': 'Invalid credentials'}, 401
        
        if not user.is_verified:
            return {'message': 'Please verify your email first'}, 401
        
        # Generate tokens
        access_token = create_access_token(identity=user.id)
        refresh_token = create_refresh_token(identity=user.id)
        
        return {
            'access_token': access_token,
            'refresh_token': refresh_token,
            'user': user.to_dict()
        }, 200

@auth_ns.route('/refresh')
class Refresh(Resource):
    @jwt_required(refresh=True)
    @auth_ns.marshal_with(auth_ns.model('RefreshResponse', {
        'access_token': fields.String
    }))
    def post(self):
        """Refresh access token"""
        current_user_id = get_jwt_identity()
        new_token = create_access_token(identity=current_user_id)
        return {'access_token': new_token}, 200

@auth_ns.route('/me')
class Me(Resource):
    @jwt_required()
    @auth_ns.marshal_with(auth_ns.model('UserResponse', {
        'user': fields.Raw
    }))
    def get(self):
        """Get current user information"""
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        if not user:
            return {'message': 'User not found'}, 404
        
        return {'user': user.to_dict()}, 200

@auth_ns.route('/logout')
class Logout(Resource):
    @jwt_required()
    @auth_ns.marshal_with(auth_ns.model('LogoutResponse', {
        'message': fields.String
    }))
    def post(self):
        """Logout user (client should discard tokens)"""
        return {'message': 'Successfully logged out'}, 200
