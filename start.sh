#!/bin/bash
set -e

echo "Starting VLOG System (Local Development)..."
echo "=========================================="

# Check if venv exists, create if not
if [ ! -d ".venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv .venv
fi

# Activate venv
source .venv/bin/activate

# Install dependencies if needed
if [ ! -f ".venv/installed" ]; then
    echo "Installing Python dependencies..."
    pip install -r requirements.txt
    touch .venv/installed
fi

# Load environment variables
if [ -f ".env" ]; then
    export $(grep -v '^#' .env | xargs)
fi

# Start backend
echo ""
echo "Starting backend on http://localhost:8000"
echo "API Docs: http://localhost:8000/docs"
echo "API Key: $API_KEYS"
echo ""
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload &
BACKEND_PID=$!

# Wait for backend to be ready
echo "Waiting for backend to start..."
sleep 3

# Start frontend (static server for simplicity)
echo ""
echo "Starting frontend..."
echo "Frontend available at: http://localhost:3000"
echo ""
cd vlog-web
python -m http.server 3000 &
FRONTEND_PID=$!

echo ""
echo "=========================================="
echo "VLOG System is running!"
echo "  Backend PID:  $BACKEND_PID"
echo "  Frontend PID: $FRONTEND_PID"
echo ""
echo "  Backend:  http://localhost:8000"
echo "  API Docs: http://localhost:8000/docs"
echo "  Frontend: http://localhost:3000"
echo ""
echo "Press Ctrl+C to stop all services"
echo "=========================================="
echo ""

# Wait for processes
trap "kill $BACKEND_PID $FRONTEND_PID 2>/dev/null; exit" INT TERM
wait $BACKEND_PID $FRONTEND_PID
