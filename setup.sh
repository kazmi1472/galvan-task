#!/bin/bash

echo "🚀 Setting up Galvan AI Authentication System"
echo "=============================================="

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8+ and try again."
    exit 1
fi

# Check if Node.js is installed
if ! command -v node &> /dev/null; then
    echo "❌ Node.js is not installed. Please install Node.js 16+ and try again."
    exit 1
fi

echo "✅ Python and Node.js are installed"

# Setup Backend
echo "📦 Setting up backend..."
cd backend

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    cp env.example .env
    echo "📝 Created .env file. Please configure your email settings for OTP functionality."
fi

echo "✅ Backend setup complete"

# Setup Frontend
echo "📦 Setting up frontend..."
cd ../frontend

# Install dependencies
npm install

# Create .env.local file if it doesn't exist
if [ ! -f .env.local ]; then
    cp env.local.example .env.local
    echo "📝 Created .env.local file"
fi

echo "✅ Frontend setup complete"

echo ""
echo "🎉 Setup complete! Next steps:"
echo "1. Configure email settings in backend/.env for OTP functionality"
echo "2. Start backend: cd backend && python run.py"
echo "3. Start frontend: cd frontend && npm run dev"
echo "4. Visit http://localhost:3000 to access the application"
echo "5. Super Admin credentials: admin@galvan.com / admin123"
echo ""
echo "📚 See README.md for detailed instructions"
