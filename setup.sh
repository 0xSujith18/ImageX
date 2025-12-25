#!/bin/bash

echo "🚀 Setting up ImageX - AI-Powered Image Similarity Search"

# Frontend setup
echo "📦 Setting up Frontend..."
cd frontend
npm install
echo "✅ Frontend dependencies installed"

# Backend setup
echo "🔧 Setting up Backend..."
cd ../backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
echo "✅ Backend dependencies installed"

# Create necessary directories
mkdir -p dataset
echo "📁 Created dataset directory"

echo "🎉 Setup complete!"
echo ""
echo "To run the application:"
echo "1. Start Backend: cd backend && python main.py"
echo "2. Start Frontend: cd frontend && npm run dev"
echo ""
echo "Then visit: http://localhost:3000"