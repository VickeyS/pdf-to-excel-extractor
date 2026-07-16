#!/bin/bash

echo "🚀 PDF to Excel Extractor - Local Setup"
echo "========================================"
echo ""

# Check for Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.10+ first."
    exit 1
fi

echo "✓ Python found: $(python3 --version)"

# Create virtual environment
echo ""
echo "📦 Setting up Python virtual environment..."
python3 -m venv venv
source venv/bin/activate

# Install dependencies
echo "📚 Installing dependencies..."
pip install -r requirements.txt

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    echo "🔧 Creating .env file..."
    cp .env.example .env
fi

echo ""
echo "✓ Setup complete!"
echo ""
echo "To start the services:"
echo ""
echo "Option 1: Using Docker Compose (easiest)"
echo "  docker-compose up"
echo ""
echo "Option 2: Manual setup"
echo "  Terminal 1 - Backend:"
echo "    source venv/bin/activate"
echo "    python app.py"
echo ""
echo "  Terminal 2 - Frontend:"
echo "    python -m http.server 8000"
echo ""
echo "Then open http://localhost:8000 in your browser"
echo ""
