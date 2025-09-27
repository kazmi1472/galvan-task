# Galvan AI Authentication System

A comprehensive authentication system with role-based access control built using Flask RestX, Next.js, and SQLite.

## Features

### 🔐 Authentication

- **User Registration** with email verification via OTP
- **Secure Login** with JWT tokens (access + refresh)
- **Email-based OTP verification** for account activation
- **Password security** with bcrypt hashing

### 👥 Role-Based Access Control

- **Super Admin** - Full system access and user management
- **Admin** - Limited administrative privileges
- **User** - Standard user access

### 🎛️ Admin Dashboard

- **User Management** - Create, read, update, delete users
- **Statistics Dashboard** - User analytics and system overview
- **Real-time Updates** - Live data refresh and notifications

### 🎨 Modern UI/UX

- **Responsive Design** - Works seamlessly on desktop and mobile
- **Clean Interface** - Professional and intuitive design
- **Toast Notifications** - Real-time feedback for user actions
- **Loading States** - Smooth user experience with proper loading indicators

## Tech Stack

### Backend

- **Flask** - Python web framework
- **Flask-RESTX** - API documentation and validation
- **SQLAlchemy** - Database ORM
- **Flask-JWT-Extended** - JWT token management
- **Flask-Mail** - Email functionality for OTP
- **SQLite** - Lightweight database
- **bcrypt** - Password hashing

### Frontend

- **Next.js 13** - React framework with App Router
- **TypeScript** - Type-safe development
- **Tailwind CSS** - Utility-first CSS framework
- **Axios** - HTTP client
- **React Hook Form** - Form management
- **React Hot Toast** - Notifications
- **Lucide React** - Beautiful icons

## Project Structure

```
Galvan/
├── backend/
│   ├── app.py                 # Main Flask application
│   ├── requirements.txt       # Python dependencies
│   ├── env.example           # Environment variables template
│   ├── auth/
│   │   ├── __init__.py
│   │   ├── models.py         # User and OTP models
│   │   └── routes.py         # Authentication endpoints
│   └── admin/
│       ├── __init__.py
│       └── routes.py         # Admin endpoints
└── frontend/
    ├── package.json          # Node.js dependencies
    ├── next.config.js        # Next.js configuration
    ├── tailwind.config.js    # Tailwind CSS configuration
    ├── tsconfig.json         # TypeScript configuration
    ├── styles/
    │   └── globals.css       # Global styles
    ├── lib/
    │   ├── api.ts           # API client configuration
    │   └── auth.ts          # Authentication utilities
    ├── contexts/
    │   └── AuthContext.tsx  # React context for auth state
    ├── components/
    │   ├── Layout.tsx       # Main layout component
    │   └── ProtectedRoute.tsx # Route protection
    └── pages/
        ├── _app.tsx         # App wrapper
        ├── index.tsx        # Home page
        ├── login.tsx        # Login page
        ├── register.tsx     # Registration page
        ├── verify-email.tsx # OTP verification
        ├── dashboard.tsx    # User dashboard
        └── admin/
            └── index.tsx    # Admin dashboard
```

## Setup Instructions

### Prerequisites

- Python 3.8+
- Node.js 16+
- npm or yarn

### Backend Setup

1. **Navigate to backend directory**

   ```bash
   cd backend
   ```

2. **Create virtual environment**

   ```bash
   python -m venv venv
   ```

3. **Activate virtual environment**

   ```bash
   # Windows
   venv\Scripts\activate

   # macOS/Linux
   source venv/bin/activate
   ```

4. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

5. **Set up environment variables**

   ```bash
   # Copy the example file
   cp env.example .env

   # Edit .env with your configuration
   # Required: MAIL_USERNAME and MAIL_PASSWORD for email functionality
   ```

6. **Run the Flask application**

   ```bash
   python app.py
   ```

   The backend will be available at `http://localhost:5000`

### Frontend Setup

1. **Navigate to frontend directory**

   ```bash
   cd frontend
   ```

2. **Install dependencies**

   ```bash
   npm install
   ```

3. **Set up environment variables**

   ```bash
   # Create .env.local file
   echo "NEXT_PUBLIC_API_URL=http://localhost:5000/api" > .env.local
   ```

4. **Run the development server**

   ```bash
   npm run dev
   ```

   The frontend will be available at `http://localhost:3000`

## Environment Variables

### Backend (.env)

```env
# Flask Configuration
SECRET_KEY=your-secret-key-here
JWT_SECRET_KEY=jwt-secret-string

# Database Configuration
SQLALCHEMY_DATABASE_URI=sqlite:///galvan_auth.db

# Email Configuration (for OTP)
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USE_TLS=True
MAIL_USERNAME=your-email@gmail.com
MAIL_PASSWORD=your-app-password

# Development
FLASK_ENV=development
FLASK_DEBUG=True
```

### Frontend (.env.local)

```env
NEXT_PUBLIC_API_URL=http://localhost:5000/api
```

## Email Configuration

To enable OTP functionality, configure your email settings:

1. **Gmail Setup**

   - Enable 2-factor authentication
   - Generate an App Password
   - Use the App Password in `MAIL_PASSWORD`

2. **Other Email Providers**
   - Update `MAIL_SERVER` and `MAIL_PORT` accordingly
   - Configure authentication as needed

## Default Credentials

### Super Admin

- **Email:** admin@galvan.com
- **Password:** admin123

## API Documentation

Once the backend is running, visit `http://localhost:5000` to access the interactive API documentation powered by Flask-RESTX.

### Key Endpoints

#### Authentication

- `POST /api/auth/register` - User registration
- `POST /api/auth/verify-otp` - Email verification
- `POST /api/auth/login` - User login
- `POST /api/auth/refresh` - Token refresh
- `GET /api/auth/me` - Get current user
- `POST /api/auth/logout` - User logout

#### Admin (Super Admin only)

- `GET /api/admin/users` - List all users
- `POST /api/admin/users` - Create new user
- `GET /api/admin/users/{id}` - Get user details
- `PUT /api/admin/users/{id}` - Update user
- `DELETE /api/admin/users/{id}` - Delete user
- `GET /api/admin/stats` - Get system statistics

## Usage Guide

### For Users

1. **Register** - Create account with email verification
2. **Verify Email** - Enter OTP sent to your email
3. **Login** - Access your dashboard
4. **Dashboard** - View profile and account information

### For Super Admin

1. **Login** with super admin credentials
2. **Access Admin Panel** - Navigate to admin dashboard
3. **Manage Users** - Create, edit, or delete user accounts
4. **View Statistics** - Monitor system usage and user activity

## Security Features

- **JWT Tokens** - Secure authentication with access and refresh tokens
- **Password Hashing** - bcrypt for secure password storage
- **Email Verification** - OTP-based account activation
- **Role-based Access** - Granular permission system
- **CORS Protection** - Cross-origin request security
- **Input Validation** - Comprehensive data validation

## Development

### Running in Development Mode

1. **Backend**

   ```bash
   cd backend
   python app.py
   ```

2. **Frontend**
   ```bash
   cd frontend
   npm run dev
   ```

### Building for Production

1. **Backend**

   ```bash
   cd backend
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:5000 app:app
   ```

2. **Frontend**
   ```bash
   cd frontend
   npm run build
   npm start
   ```

## Troubleshooting

### Common Issues

1. **Email not sending**

   - Check email credentials in `.env`
   - Verify SMTP settings
   - Check firewall/network restrictions

2. **Database errors**

   - Ensure SQLite file permissions
   - Check database path in configuration

3. **CORS issues**

   - Verify API URL in frontend configuration
   - Check backend CORS settings

4. **Token expiration**
   - Tokens automatically refresh
   - Check token expiration settings
