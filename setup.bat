@echo off
echo 🚀 Setting up Galvan AI Authentication System
echo ==============================================

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed. Please install Python 3.8+ and try again.
    pause
    exit /b 1
)

REM Check if Node.js is installed
node --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Node.js is not installed. Please install Node.js 16+ and try again.
    pause
    exit /b 1
)

echo ✅ Python and Node.js are installed

REM Setup Backend
echo 📦 Setting up backend...
cd backend

REM Create virtual environment
python -m venv venv
call venv\Scripts\activate.bat

REM Install dependencies
pip install -r requirements.txt

REM Create .env file if it doesn't exist
if not exist .env (
    copy env.example .env
    echo 📝 Created .env file. Please configure your email settings for OTP functionality.
)

echo ✅ Backend setup complete

REM Setup Frontend
echo 📦 Setting up frontend...
cd ..\frontend

REM Install dependencies
npm install

REM Create .env.local file if it doesn't exist
if not exist .env.local (
    copy env.local.example .env.local
    echo 📝 Created .env.local file
)

echo ✅ Frontend setup complete

echo.
echo 🎉 Setup complete! Next steps:
echo 1. Configure email settings in backend\.env for OTP functionality
echo 2. Start backend: cd backend ^&^& python run.py
echo 3. Start frontend: cd frontend ^&^& npm run dev
echo 4. Visit http://localhost:3000 to access the application
echo 5. Super Admin credentials: admin@galvan.com / admin123
echo.
echo 📚 See README.md for detailed instructions
pause
