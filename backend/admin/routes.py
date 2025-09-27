from flask import request
from flask_restx import Namespace, Resource, fields
from flask_jwt_extended import jwt_required, get_jwt_identity
from datetime import datetime, timedelta

from app import db
from auth.models import User, OTP

admin_ns = Namespace('admin', description='Admin operations')

# Decorator to check if user is super admin
def super_admin_required(f):
    def decorated_function(*args, **kwargs):
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        if not user or user.role != 'super_admin':
            return {'message': 'Super admin access required'}, 403
        return f(*args, **kwargs)
    return decorated_function

# Request/Response models
create_user_model = admin_ns.model('CreateUser', {
    'first_name': fields.String(required=True, description='First name'),
    'last_name': fields.String(required=True, description='Last name'),
    'email': fields.String(required=True, description='Email address'),
    'password': fields.String(required=True, description='Password'),
    'mobile_number': fields.String(required=True, description='Mobile number'),
    'role': fields.String(required=True, description='User role', enum=['user', 'admin'])
})

update_user_model = admin_ns.model('UpdateUser', {
    'first_name': fields.String(description='First name'),
    'last_name': fields.String(description='Last name'),
    'mobile_number': fields.String(description='Mobile number'),
    'role': fields.String(description='User role', enum=['user', 'admin']),
    'is_verified': fields.Boolean(description='Verification status')
})

@admin_ns.route('/users')
class UsersList(Resource):
    @jwt_required()
    @super_admin_required
    @admin_ns.marshal_with(admin_ns.model('UsersListResponse', {
        'users': fields.List(fields.Raw),
        'total': fields.Integer
    }))
    def get(self):
        """Get all users (Super Admin only)"""
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        
        users = User.query.paginate(
            page=page, per_page=per_page, error_out=False
        )
        
        return {
            'users': [user.to_dict() for user in users.items],
            'total': users.total
        }, 200
    
    @jwt_required()
    @super_admin_required
    @admin_ns.expect(create_user_model)
    @admin_ns.marshal_with(admin_ns.model('CreateUserResponse', {
        'message': fields.String,
        'user': fields.Raw
    }))
    def post(self):
        """Create a new user (Super Admin only)"""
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
            role=data.get('role', 'user'),
            is_verified=True  # Admin-created users are auto-verified
        )
        user.set_password(data['password'])
        
        db.session.add(user)
        db.session.commit()
        
        return {
            'message': 'User created successfully',
            'user': user.to_dict()
        }, 201

@admin_ns.route('/users/<int:user_id>')
class UserDetail(Resource):
    @jwt_required()
    @super_admin_required
    @admin_ns.marshal_with(admin_ns.model('UserDetailResponse', {
        'user': fields.Raw
    }))
    def get(self, user_id):
        """Get user details (Super Admin only)"""
        user = User.query.get(user_id)
        if not user:
            return {'message': 'User not found'}, 404
        
        return {'user': user.to_dict()}, 200
    
    @jwt_required()
    @super_admin_required
    @admin_ns.expect(update_user_model)
    @admin_ns.marshal_with(admin_ns.model('UpdateUserResponse', {
        'message': fields.String,
        'user': fields.Raw
    }))
    def put(self, user_id):
        """Update user (Super Admin only)"""
        user = User.query.get(user_id)
        if not user:
            return {'message': 'User not found'}, 404
        
        data = request.get_json()
        
        # Update fields if provided
        if 'first_name' in data:
            user.first_name = data['first_name']
        if 'last_name' in data:
            user.last_name = data['last_name']
        if 'mobile_number' in data:
            user.mobile_number = data['mobile_number']
        if 'role' in data:
            user.role = data['role']
        if 'is_verified' in data:
            user.is_verified = data['is_verified']
        
        user.updated_at = datetime.utcnow()
        db.session.commit()
        
        return {
            'message': 'User updated successfully',
            'user': user.to_dict()
        }, 200
    
    @jwt_required()
    @super_admin_required
    @admin_ns.marshal_with(admin_ns.model('DeleteUserResponse', {
        'message': fields.String
    }))
    def delete(self, user_id):
        """Delete user (Super Admin only)"""
        user = User.query.get(user_id)
        if not user:
            return {'message': 'User not found'}, 404
        
        # Prevent deletion of super admin
        if user.role == 'super_admin':
            return {'message': 'Cannot delete super admin'}, 400
        
        db.session.delete(user)
        db.session.commit()
        
        return {'message': 'User deleted successfully'}, 200

@admin_ns.route('/stats')
class AdminStats(Resource):
    @jwt_required()
    @super_admin_required
    @admin_ns.marshal_with(admin_ns.model('StatsResponse', {
        'total_users': fields.Integer,
        'verified_users': fields.Integer,
        'unverified_users': fields.Integer,
        'admin_users': fields.Integer,
        'regular_users': fields.Integer
    }))
    def get(self):
        """Get admin statistics (Super Admin only)"""
        total_users = User.query.count()
        verified_users = User.query.filter_by(is_verified=True).count()
        unverified_users = total_users - verified_users
        admin_users = User.query.filter_by(role='admin').count()
        regular_users = User.query.filter_by(role='user').count()
        
        return {
            'total_users': total_users,
            'verified_users': verified_users,
            'unverified_users': unverified_users,
            'admin_users': admin_users,
            'regular_users': regular_users
        }, 200
