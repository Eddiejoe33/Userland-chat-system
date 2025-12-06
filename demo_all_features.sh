#!/bin/bash

echo "===================================================================="
echo "USERLAND COMPLETE AUTOMATION SYSTEM DEMO"
echo "===================================================================="
echo ""
echo "This demo will start all components of the Userland system:"
echo "1. Main Chat Server (production_server.py)"
echo "2. Web Interface (web_interface/app.py)"
echo "3. REST API (rest_api/api.py)"
echo "4. Automation Dashboard (advanced_automation/dashboard.py)"
echo ""
echo "Press Ctrl+C to stop all components"
echo "===================================================================="

# Function to cleanup
cleanup() {
    echo ""
    echo "Shutting down all components..."
    kill $SERVER_PID 2>/dev/null
    kill $WEB_PID 2>/dev/null
    kill $API_PID 2>/dev/null
    kill $DASHBOARD_PID 2>/dev/null
    echo "All components stopped"
    exit 0
}

trap cleanup SIGINT SIGTERM

# Start main chat server
echo "Starting Main Chat Server..."
python3 production_server.py &
SERVER_PID=$!
sleep 3

# Start web interface
echo "Starting Web Interface..."
cd web_interface
python3 app.py &
WEB_PID=$!
cd ..
sleep 2

# Start REST API
echo "Starting REST API..."
cd rest_api
python3 api.py &
API_PID=$!
cd ..
sleep 2

# Start automation dashboard
echo "Starting Automation Dashboard..."
cd advanced_automation
python3 dashboard.py &
DASHBOARD_PID=$!
cd ..
sleep 3

echo ""
echo "===================================================================="
echo "ALL SYSTEMS ARE NOW RUNNING!"
echo "===================================================================="
echo ""
echo "Access the following services:"
echo ""
echo "1. MAIN CHAT SERVER"
echo "   Connect with: python3 prod_client.py YourName"
echo "   Port: 8765"
echo ""
echo "2. WEB INTERFACE"
echo "   URL: http://localhost:5000"
echo "   Modern web interface for chatting"
echo ""
echo "3. REST API"
echo "   URL: http://localhost:5001"
echo "   Try: curl http://localhost:5001/api/stats"
echo "   Documentation: http://localhost:5001"
echo ""
echo "4. AUTOMATION DASHBOARD"
echo "   URL: http://localhost:5002"
echo "   Monitor and control automation in real-time"
echo ""
echo "===================================================================="
echo "DEMO AUTOMATION SCENARIOS TO TRY:"
echo "===================================================================="
echo ""
echo "Scenario 1: Automated Conversation"
echo "   Terminal 1: python3 prod_client.py AutoBot1 --auto --target AutoBot2"
echo "   Terminal 2: python3 prod_client.py AutoBot2"
echo ""
echo "Scenario 2: Web Interface Chat"
echo "   1. Open http://localhost:5000 in browser"
echo "   2. Enter username and start chatting"
echo "   3. Open another browser window with different username"
echo ""
echo "Scenario 3: API Integration"
echo "   curl -X POST http://localhost:5001/api/messages/send \\"
echo "        -H \"Content-Type: application/json\" \\"
echo "        -d '{\"sender\":\"APIUser\",\"content\":\"Hello from API!\"}'"
echo ""
echo "Scenario 4: Dashboard Monitoring"
echo "   1. Open http://localhost:5002"
echo "   2. Watch real-time metrics update"
echo "   3. Send test messages to trigger automations"
echo ""
echo "===================================================================="
echo "Press Enter to stop all components and exit..."
read -r

cleanup
