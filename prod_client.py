#!/usr/bin/env python3
"""
Production chat client
"""
import asyncio
import json
import sys

async def chat_client(username):
    print(f"Connecting as {username}...")
    
    reader, writer = await asyncio.open_connection('127.0.0.1', 8765)
    
    # Authentication
    auth_prompt = await reader.readline()
    data = json.loads(auth_prompt.decode())
    print(f"Server: {data.get('message')}")
    
    # Send username
    writer.write((username + '\n').encode())
    await writer.drain()
    
    # Get response
    response = await reader.readline()
    data = json.loads(response.decode())
    print(f"Server: {data.get('message')}")
    
    # Check for pending messages
    print("Checking for pending messages...")
    try:
        while True:
            data = await asyncio.wait_for(reader.readline(), timeout=0.5)
            if data:
                msg = json.loads(data.decode())
                if msg.get('type') == 'pending_message':
                    print(f"\n[PENDING from {msg.get('from')}]: {msg.get('content')}")
    except asyncio.TimeoutError:
        pass
    
    print(f"\nWelcome {username}! Type /help for commands")
    print(f"{username}> ", end='', flush=True)
    
    async def receive_messages():
        while True:
            try:
                data = await reader.readline()
                if not data:
                    break
                
                msg = json.loads(data.decode())
                msg_type = msg.get('type')
                
                if msg_type == 'message':
                    print(f"\n[{msg.get('sender')}]: {msg.get('content')}")
                elif msg_type == 'private':
                    print(f"\n[PRIVATE from {msg.get('from')}]: {msg.get('content')}")
                elif msg_type == 'user_online':
                    print(f"\n[SYSTEM] {msg.get('user')} came online")
                elif msg_type == 'user_offline':
                    print(f"\n[SYSTEM] {msg.get('user')} went offline")
                elif msg_type in ['help', 'user_list', 'stats', 'history', 'system']:
                    print(f"\n[SYSTEM] {msg.get('content', msg.get('message', ''))}")
                
                print(f"{username}> ", end='', flush=True)
                
            except (ConnectionError, json.JSONDecodeError):
                break
    
    # Start receiver
    receive_task = asyncio.create_task(receive_messages())
    
    try:
        while True:
            # Read input
            try:
                message = await asyncio.get_event_loop().run_in_executor(
                    None, input
                )
                
                if message.lower() == '/quit':
                    break
                
                writer.write((message + '\n').encode())
                await writer.drain()
                print(f"{username}> ", end='', flush=True)
                
            except (EOFError, KeyboardInterrupt):
                break
                
    finally:
        receive_task.cancel()
        await receive_task
        
        writer.close()
        await writer.wait_closed()
        print("\nDisconnected")

async def automated_prod_client(username, target=None):
    """Automated production client"""
    print(f"🤖 {username}: Connecting in automated mode...")
    
    reader, writer = await asyncio.open_connection('127.0.0.1', 8765)
    
    # Authenticate
    await reader.readline()
    writer.write((username + '\n').encode())
    await writer.drain()
    await reader.readline()
    
    print(f"🤖 {username}: Connected!")
    
    if target:
        messages = [
            "Hello from automated production client!",
            "This system has database persistence",
            "Messages are stored even when offline",
            "Everything is fully automated",
            "Goodbye!"
        ]
        
        for i, msg in enumerate(messages, 1):
            command = f"@{target} {msg}"
            writer.write((command + '\n').encode())
            await writer.drain()
            print(f"🤖 {username} → {target}: {msg}")
            await asyncio.sleep(2)
    
    # Listen for responses
    print(f"🤖 {username}: Listening for responses...")
    try:
        while True:
            data = await asyncio.wait_for(reader.readline(), timeout=5.0)
            if data:
                msg = json.loads(data.decode())
                if msg.get('type') == 'private':
                    print(f"🤖 {username} ← {msg.get('from')}: {msg.get('content')}")
    except asyncio.TimeoutError:
        pass
    
    writer.close()
    await writer.wait_closed()
    print(f"🤖 {username}: Disconnected")

async def main():
    if len(sys.argv) < 2:
        print("Usage: python3 prod_client.py <username> [--auto] [--target username]")
        return
    
    username = sys.argv[1]
    auto_mode = '--auto' in sys.argv
    target = None
    
    if '--target' in sys.argv:
        idx = sys.argv.index('--target')
        if idx + 1 < len(sys.argv):
            target = sys.argv[idx + 1]
    
    if auto_mode:
        await automated_prod_client(username, target)
    else:
        await chat_client(username)

if __name__ == "__main__":
    asyncio.run(main())
