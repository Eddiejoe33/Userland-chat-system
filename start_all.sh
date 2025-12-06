#!/bin/bash

echo "Starting Userland Complete System..."

# Kill any existing processes on these ports
kill $(lsof -t -i:8765) 2>/dev/null
kill $(lsof -t -i:5000) 2>/dev/null
kill $(lsof -t -i:5001) 2>/dev/null
kill $(lsof -t -i:5002) 2>/dev/null
sleep 2

echo "1. Starting Main Chat Server (port 8765)..."
python3 production_server.py &
SERVER_PID=$!
sleep 3

echo "2. Starting Web Interface (port 5000)..."
cd web_interface
python3 app.py &
WEB_PID=$!
cd ..
sleep 2

echo "3. Starting REST API (port 5001)..."
cd rest_api
python3 api.py &
API_PID=$!
cd ..
sleep 2

echo "4. Starting Automation Dashboard (port 5002)..."
cd advanced_automation
python3 dashboard.py &
DASH_PID=$!
cd ..
sleep 3

echo ""
echo "================================================"
echo "SYSTEM STARTED SUCCESSFULLY!"
echo "================================================"
echo ""
echo "Access Points:"
echo "• Web Interface:    http://localhost:5000"
echo "• REST API Docs:    http://localhost:5001"
echo "• Dashboard:        http://localhost:5002"
echo "• Chat Server:      localhost:8765"
echo ""
echo "Test Commands (run in new terminal):"
echo "• python3 prod_client.py YourName"
echo "• curl http://localhost:5001/api/health"
echo ""
echo "Press Ctrl+C in this terminal to stop all services"
echo "================================================"

# Wait for Ctrl+C
trap "cleanup" INT TERM

cleanup() {
    echo ""
    echo "Shutting down services..."
    kill $SERVER_PID 2>/dev/null
    kill $WEB_PID 2>/dev/null
    kill $API_PID 2>/dev/null
    kill $DASH_PID 2>/dev/null
    echo "All services stopped."
    exit 0
}

# Keep script running
while true; do
    sleep 1
done
