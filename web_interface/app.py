#!/usr/bin/env python3
"""
Web interface for Userland chat system
"""
from flask import Flask, render_template_string
import asyncio
import websockets
import json
import threading

app = Flask(__name__)

# HTML template
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>Userland Chat - Web Interface</title>
    <style>
        * { box-sizing: border-box; }
        body { 
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, sans-serif;
            margin: 0; padding: 20px; background: #f5f5f5;
        }
        .container {
            max-width: 1000px; margin: 0 auto; background: white;
            border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            overflow: hidden;
        }
        .header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white; padding: 20px; text-align: center;
        }
        .header h1 { margin: 0; font-size: 24px; }
        .header .subtitle { opacity: 0.8; margin-top: 5px; }
        
        .chat-area {
            display: flex; height: 600px;
        }
        
        .sidebar {
            width: 250px; background: #f8f9fa; border-right: 1px solid #e9ecef;
            padding: 20px; overflow-y: auto;
        }
        
        .users-list h3 { margin-top: 0; color: #495057; }
        .user-item {
            padding: 10px; margin: 5px 0; background: white;
            border-radius: 5px; border: 1px solid #e9ecef;
            display: flex; align-items: center;
        }
        .user-status { width: 10px; height: 10px; border-radius: 50%; margin-right: 10px; }
        .user-status.online { background: #28a745; }
        .user-status.offline { background: #dc3545; }
        
        .chat-main {
            flex: 1; display: flex; flex-direction: column;
        }
        
        .messages {
            flex: 1; padding: 20px; overflow-y: auto;
            background: #fafafa;
        }
        
        .message {
            margin: 10px 0; padding: 12px 15px; border-radius: 15px;
            max-width: 70%; position: relative;
            animation: fadeIn 0.3s ease-in;
        }
        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(10px); }
            to { opacity: 1; transform: translateY(0); }
        }
        
        .message.received {
            background: white; border: 1px solid #e9ecef;
            align-self: flex-start; margin-right: auto;
            border-top-left-radius: 5px;
        }
        
        .message.sent {
            background: #007bff; color: white; align-self: flex-end;
            margin-left: auto; border-top-right-radius: 5px;
        }
        
        .message.system {
            background: #fff3cd; color: #856404; text-align: center;
            max-width: 90%; margin: 10px auto; border-radius: 5px;
            font-size: 0.9em;
        }
        
        .message-header {
            font-size: 0.8em; opacity: 0.7; margin-bottom: 5px;
        }
        
        .input-area {
            padding: 20px; background: white; border-top: 1px solid #e9ecef;
            display: flex; gap: 10px;
        }
        
        #messageInput {
            flex: 1; padding: 12px 15px; border: 2px solid #e9ecef;
            border-radius: 25px; font-size: 16px; outline: none;
            transition: border-color 0.3s;
        }
        #messageInput:focus { border-color: #007bff; }
        
        #sendButton {
            background: #007bff; color: white; border: none;
            border-radius: 25px; padding: 0 30px; font-size: 16px;
            cursor: pointer; transition: background 0.3s;
        }
        #sendButton:hover { background: #0056b3; }
        #sendButton:disabled { background: #6c757d; cursor: not-allowed; }
        
        .automation-panel {
            margin-top: 20px; padding: 15px; background: white;
            border-radius: 5px; border: 1px solid #e9ecef;
        }
        
        .automation-panel h3 { margin-top: 0; color: #495057; }
        
        .automation-rule {
            padding: 10px; margin: 5px 0; background: #f8f9fa;
            border-radius: 5px; font-size: 0.9em;
        }
        
        .stats {
            display: grid; grid-template-columns: repeat(3, 1fr);
            gap: 10px; margin-top: 15px;
        }
        
        .stat-box {
            background: white; padding: 10px; border-radius: 5px;
            text-align: center; border: 1px solid #e9ecef;
        }
        
        .stat-value {
            font-size: 1.5em; font-weight: bold; color: #007bff;
        }
        
        .stat-label {
            font-size: 0.8em; color: #6c757d; margin-top: 5px;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>Userland Chat Automation System</h1>
            <div class="subtitle">Real-time messaging with zero manual refreshing</div>
        </div>
        
        <div class="chat-area">
            <div class="sidebar">
                <div class="users-list">
                    <h3>Online Users</h3>
                    <div id="usersContainer">
                        <div class="user-item">
                            <div class="user-status online"></div>
                            <span>Loading...</span>
                        </div>
                    </div>
                </div>
                
                <div class="automation-panel">
                    <h3>Active Automations</h3>
                    <div id="automationsContainer">
                        <div class="automation-rule">
                            Auto-reply: Responds to greetings
                        </div>
                        <div class="automation-rule">
                            Keyword monitoring: Alerts on "urgent"
                        </div>
                        <div class="automation-rule">
                            Message scheduling: Queue for offline users
                        </div>
                    </div>
                    
                    <div class="stats">
                        <div class="stat-box">
                            <div class="stat-value" id="messageCount">0</div>
                            <div class="stat-label">Messages</div>
                        </div>
                        <div class="stat-box">
                            <div class="stat-value" id="userCount">0</div>
                            <div class="stat-label">Users</div>
                        </div>
                        <div class="stat-box">
                            <div class="stat-value" id="autoCount">3</div>
                            <div class="stat-label">Automations</div>
                        </div>
                    </div>
                </div>
            </div>
            
            <div class="chat-main">
                <div class="messages" id="messagesContainer">
                    <div class="message system">
                        Welcome to Userland Chat! Connecting to server...
                    </div>
                </div>
                
                <div class="input-area">
                    <input type="text" id="usernameInput" placeholder="Your name" value="WebUser" style="width: 150px;">
                    <input type="text" id="messageInput" placeholder="Type your message here...">
                    <button id="sendButton" onclick="sendMessage()">Send</button>
                </div>
            </div>
        </div>
    </div>
    
    <script>
        let ws = null;
        let messageCount = 0;
        let onlineUsers = [];
        
        function connectWebSocket() {
            const username = document.getElementById('usernameInput').value || 'Anonymous';
            ws = new WebSocket(`ws://localhost:8765/ws/${username}`);
            
            ws.onopen = () => {
                addSystemMessage('Connected to chat server as ' + username);
                updateUIStatus('connected');
            };
            
            ws.onmessage = (event) => {
                try {
                    const data = JSON.parse(event.data);
                    handleIncomingMessage(data);
                } catch (e) {
                    console.error('Error parsing message:', e);
                }
            };
            
            ws.onclose = () => {
                addSystemMessage('Disconnected from server');
                updateUIStatus('disconnected');
                // Try to reconnect after 3 seconds
                setTimeout(connectWebSocket, 3000);
            };
            
            ws.onerror = (error) => {
                console.error('WebSocket error:', error);
            };
        }
        
        function handleIncomingMessage(data) {
            const type = data.type;
            
            switch(type) {
                case 'message':
                    addMessage('received', data.sender, data.content);
                    messageCount++;
                    updateStats();
                    break;
                    
                case 'private':
                    addMessage('received', data.from, data.content, true);
                    messageCount++;
                    updateStats();
                    break;
                    
                case 'user_online':
                    addSystemMessage(`${data.user} joined the chat`);
                    addUser(data.user, true);
                    break;
                    
                case 'user_offline':
                    addSystemMessage(`${data.user} left the chat`);
                    removeUser(data.user);
                    break;
                    
                case 'user_list':
                    updateUserList(data.users);
                    break;
                    
                case 'system':
                    addSystemMessage(data.message);
                    break;
                    
                default:
                    console.log('Unhandled message type:', type, data);
            }
        }
        
        function addMessage(type, sender, content, isPrivate = false) {
            const messagesContainer = document.getElementById('messagesContainer');
            const messageDiv = document.createElement('div');
            
            messageDiv.className = `message ${type === 'sent' ? 'sent' : 'received'}`;
            if (isPrivate) {
                messageDiv.innerHTML = `
                    <div class="message-header">🔒 ${sender} (Private)</div>
                    <div class="message-content">${escapeHtml(content)}</div>
                `;
            } else {
                messageDiv.innerHTML = `
                    <div class="message-header">${sender}</div>
                    <div class="message-content">${escapeHtml(content)}</div>
                `;
            }
            
            messagesContainer.appendChild(messageDiv);
            messagesContainer.scrollTop = messagesContainer.scrollHeight;
        }
        
        function addSystemMessage(content) {
            const messagesContainer = document.getElementById('messagesContainer');
            const messageDiv = document.createElement('div');
            
            messageDiv.className = 'message system';
            messageDiv.textContent = content;
            
            messagesContainer.appendChild(messageDiv);
            messagesContainer.scrollTop = messagesContainer.scrollHeight;
        }
        
        function addUser(username, isOnline) {
            const usersContainer = document.getElementById('usersContainer');
            
            // Remove if already exists
            removeUser(username);
            
            const userDiv = document.createElement('div');
            userDiv.className = 'user-item';
            userDiv.id = `user-${username}`;
            userDiv.innerHTML = `
                <div class="user-status ${isOnline ? 'online' : 'offline'}"></div>
                <span>${escapeHtml(username)}</span>
            `;
            
            usersContainer.appendChild(userDiv);
            updateUserCount();
        }
        
        function removeUser(username) {
            const userElement = document.getElementById(`user-${username}`);
            if (userElement) {
                userElement.remove();
                updateUserCount();
            }
        }
        
        function updateUserList(users) {
            const usersContainer = document.getElementById('usersContainer');
            usersContainer.innerHTML = '';
            
            users.forEach(user => {
                addUser(user, true);
            });
        }
        
        function updateUserCount() {
            const userElements = document.querySelectorAll('.user-item');
            document.getElementById('userCount').textContent = userElements.length;
        }
        
        function updateStats() {
            document.getElementById('messageCount').textContent = messageCount;
        }
        
        function updateUIStatus(status) {
            const sendButton = document.getElementById('sendButton');
            const messageInput = document.getElementById('messageInput');
            
            if (status === 'connected') {
                sendButton.disabled = false;
                sendButton.textContent = 'Send';
                messageInput.placeholder = 'Type your message here...';
            } else {
                sendButton.disabled = true;
                sendButton.textContent = 'Connecting...';
                messageInput.placeholder = 'Waiting for connection...';
            }
        }
        
        function sendMessage() {
            if (!ws || ws.readyState !== WebSocket.OPEN) {
                addSystemMessage('Not connected to server');
                return;
            }
            
            const messageInput = document.getElementById('messageInput');
            const username = document.getElementById('usernameInput').value || 'Anonymous';
            const message = messageInput.value.trim();
            
            if (!message) return;
            
            // Check if it's a command
            if (message.startsWith('/')) {
                handleCommand(message);
                messageInput.value = '';
                return;
            }
            
            // Send message
            ws.send(JSON.stringify({
                type: 'message',
                content: message,
                sender: username
            }));
            
            // Add to UI
            addMessage('sent', username, message);
            messageCount++;
            updateStats();
            
            // Clear input
            messageInput.value = '';
            messageInput.focus();
        }
        
        function handleCommand(command) {
            if (!ws || ws.readyState !== WebSocket.OPEN) {
                addSystemMessage('Not connected to server');
                return;
            }
            
            ws.send(JSON.stringify({
                type: 'command',
                content: command
            }));
            
            addSystemMessage(`Sent command: ${command}`);
        }
        
        function escapeHtml(text) {
            const div = document.createElement('div');
            div.textContent = text;
            return div.innerHTML;
        }
        
        // Initialize
        document.addEventListener('DOMContentLoaded', () => {
            // Connect to WebSocket
            connectWebSocket();
            
            // Setup enter key to send message
            document.getElementById('messageInput').addEventListener('keypress', (e) => {
                if (e.key === 'Enter') {
                    sendMessage();
                }
            });
            
            // Update username when changed
            document.getElementById('usernameInput').addEventListener('change', () => {
                if (ws && ws.readyState === WebSocket.OPEN) {
                    ws.close();
                }
                connectWebSocket();
            });
            
            // Request user list every 10 seconds
            setInterval(() => {
                if (ws && ws.readyState === WebSocket.OPEN) {
                    ws.send(JSON.stringify({ type: 'get_users' }));
                }
            }, 10000);
            
            // Initial stats
            updateStats();
            updateUserCount();
        });
    </script>
</body>
</html>
'''

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/api/stats')
def get_stats():
    """Get chat statistics"""
    return {
        'status': 'online',
        'features': ['real-time', 'automation', 'persistence'],
        'automation_rules': 3,
        'description': 'Userland Chat Automation System'
    }

@app.route('/api/automation')
def get_automation():
    """Get automation rules"""
    return {
        'rules': [
            {'name': 'Auto-reply', 'description': 'Responds to greetings automatically'},
            {'name': 'Keyword Monitor', 'description': 'Alerts on urgent keywords'},
            {'name': 'Message Queue', 'description': 'Stores messages for offline users'}
        ]
    }

def run_websocket_server():
    """Run WebSocket server in background"""
    async def handler(websocket, path):
        # Simple WebSocket handler for web interface
        async for message in websocket:
            data = json.loads(message)
            # Echo back for demo
            await websocket.send(json.dumps({
                'type': 'echo',
                'message': 'WebSocket connected',
                'data': data
            }))
    
    # Note: This is a simplified version - in production, use the main chat server
    print("Note: Web interface WebSocket is simplified. Use production_server.py for full functionality")

if __name__ == '__main__':
    print("Starting Userland Web Interface...")
    print("Open http://localhost:5000 in your browser")
    print("Note: Make sure production_server.py is running on port 8765")
    app.run(debug=True, port=5000)
