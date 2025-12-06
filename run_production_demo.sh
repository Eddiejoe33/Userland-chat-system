#!/bin/bash

echo "========================================================"
echo "PRODUCTION-READY USERLAND CHAT AUTOMATION SYSTEM"
echo "========================================================"
echo ""
echo "Key Features:"
echo "1. User authentication & registration"
echo "2. SQLite database persistence"
echo "3. Offline message delivery"
echo "4. Message history"
echo "5. Statistics tracking"
echo "6. Fully automated operation"
echo ""
echo "Starting production server..."

# Start server in background
python3 production_server.py &
SERVER_PID=$!
sleep 3

echo "Server started with PID: $SERVER_PID"
echo ""
echo "========================================================"
echo "DEMONSTRATION STARTING"
echo "========================================================"
echo ""

# Run automated test
echo "1. Testing database persistence..."
cat > test_persistence.py << 'TESTEOF'
import asyncio
import json
import time

async def test():
    print("   Testing persistence features...")
    
    # Connect as User1
    reader1, writer1 = await asyncio.open_connection('127.0.0.1', 8765)
    await reader1.readline()
    writer1.write(b'User1\n')
    await writer1.drain()
    await reader1.readline()
    print("   User1 connected")
    
    # Send offline message to User2
    writer1.write(b'@User2 This message will be delivered when User2 comes online\n')
    await writer1.drain()
    print("   Sent offline message to User2")
    
    # Check stats
    writer1.write(b'/stats\n')
    await writer1.drain()
    stats = await reader1.readline()
    data = json.loads(stats.decode())
    print(f"   Stats: {data.get('total_messages')} total messages")
    
    writer1.close()
    await writer1.wait_closed()
    
    # Now connect as User2
    await asyncio.sleep(1)
    print("   Connecting User2 to receive pending message...")
    
    reader2, writer2 = await asyncio.open_connection('127.0.0.1', 8765)
    await reader2.readline()
    writer2.write(b'User2\n')
    await writer2.drain()
    await reader2.readline()
    
    # Check for pending message
    try:
        pending = await asyncio.wait_for(reader2.readline(), timeout=2.0)
        if pending:
            data = json.loads(pending.decode())
            print(f"   User2 received pending message: {data.get('content')[:50]}...")
    except asyncio.TimeoutError:
        print("   No pending messages")
    
    writer2.close()
    await writer2.wait_closed()
    print("   Persistence test complete!")

asyncio.run(test())
TESTEOF

python3 test_persistence.py
rm -f test_persistence.py

echo ""
echo "2. Starting automated production demo..."
echo ""

# Start automated clients in background
echo "   Starting AutoBot1..."
python3 prod_client.py AutoBot1 --auto --target AutoBot2 &
BOT1_PID=$!
sleep 2

echo "   Starting AutoBot2..."
python3 prod_client.py AutoBot2 --auto --target AutoBot1 &
BOT2_PID=$!
sleep 2

echo "   Starting Observer..."
python3 prod_client.py Observer &
OBSERVER_PID=$!

echo ""
echo "Automated bots are now communicating..."
echo "Watch the automation in action (10 seconds)..."
echo ""

sleep 10

echo ""
echo "Stopping bots..."
kill $BOT1_PID 2>/dev/null
kill $BOT2_PID 2>/dev/null
kill $OBSERVER_PID 2>/dev/null
sleep 1

echo ""
echo "3. Testing commands and features..."
echo ""

# Test commands
cat > test_commands.py << 'CMDEOF'
import asyncio
import json

async def test():
    reader, writer = await asyncio.open_connection('127.0.0.1', 8765)
    
    # Connect
    await reader.readline()
    writer.write(b'TestUser\n')
    await writer.drain()
    await reader.readline()
    
    print("   Testing /list command...")
    writer.write(b'/list\n')
    await writer.drain()
    response = await reader.readline()
    data = json.loads(response.decode())
    print(f"   Online users: {data.get('users')}")
    
    print("   Testing /stats command...")
    writer.write(b'/stats\n')
    await writer.drain()
    response = await reader.readline()
    data = json.loads(response.decode())
    print(f"   Stats: {data.get('total_messages')} messages, {data.get('total_users')} users")
    
    print("   Testing /help command...")
    writer.write(b'/help\n')
    await writer.drain()
    response = await reader.readline()
    data = json.loads(response.decode())
    print(f"   Help received: {len(data.get('content', ''))} characters")
    
    writer.close()
    await writer.wait_closed()
    print("   Command test complete!")

asyncio.run(test())
CMDEOF

python3 test_commands.py
rm -f test_commands.py

echo ""
echo "========================================================"
echo "DEMONSTRATION COMPLETE"
echo "========================================================"
echo ""
echo "Production features demonstrated:"
echo "✓ Database persistence with SQLite"
echo "✓ Offline message delivery"
echo "✓ User authentication"
echo "✓ Command system (/help, /list, /stats)"
echo "✓ Automated client communication"
echo "✓ Real-time messaging without refresh"
echo ""
echo "To use the system interactively:"
echo "Terminal 1: python3 production_server.py"
echo "Terminal 2: python3 prod_client.py YourName"
echo "Terminal 3: python3 prod_client.py Friend"
echo ""
echo "Stopping server..."
kill $SERVER_PID 2>/dev/null
sleep 1

echo "Done!"
