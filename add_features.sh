#!/bin/bash

echo "Adding advanced features to Userland system..."

# 1. Web Interface
cat > web_interface.py << 'WEBEOF'
#!/usr/bin/env python3
"""
Web interface for Userland chat system
"""
from flask import Flask, render_template, request, jsonify
import sqlite3
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def index():
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Userland Chat - Web Interface</title>
        <style>
            body { font-family: Arial; max-width: 800px; margin: 0 auto; padding: 20px; }
            #chat { border: 1px solid #ccc; height: 400px; overflow-y: scroll; padding: 10px; margin-bottom: 10px; }
            .message { margin: 5px 0; padding: 8px; background: #f0f0f0; border-radius: 5px; }
            .message.user { background: #e3f2fd; }
            .message.system { background: #fff3e0; }
            input, button { padding: 10px; margin: 5px 0; }
            #message { width: 70%; }
        </style>
    </head>
    <body>
        <h1>Userland Chat System</h1>
        <div id="chat"></div>
        <input type="text" id="username" placeholder="Your name" value="WebUser">
        <input type="text" id="message" placeholder="Type message here...">
        <button onclick="sendMessage()">Send</button>
        <button onclick="connectWebSocket()">Connect</button>
        
        <script>
            let ws = null;
            
            function connectWebSocket() {
                const username = document.getElementById('username').value;
                ws = new WebSocket(`ws://localhost:8765/ws/${username}`);
                
                ws.onopen = () => {
                    addMessage('system', 'Connected to chat server');
                };
                
                ws.onmessage = (event) => {
                    const data = JSON.parse(event.data);
                    addMessage(data.type === 'system' ? 'system' : 'user', 
                               data.message || data.content || JSON.stringify(data));
                };
                
                ws.onclose = () => {
                    addMessage('system', 'Disconnected from server');
                };
            }
            
            function sendMessage() {
                if (!ws) {
                    alert('Connect first!');
                    return;
                }
                const message = document.getElementById('message').value;
                const username = document.getElementById('username').value;
                
                ws.send(JSON.stringify({
                    type: 'message',
                    content: message,
                    sender: username
                }));
                
                document.getElementById('message').value = '';
                addMessage('user', `${username}: ${message}`);
            }
            
            function addMessage(type, text) {
                const chat = document.getElementById('chat');
                const div = document.createElement('div');
                div.className = `message ${type}`;
                div.textContent = text;
                chat.appendChild(div);
                chat.scrollTop = chat.scrollHeight;
            }
            
            // Auto-connect on page load
            window.onload = () => setTimeout(connectWebSocket, 1000);
        </script>
    </body>
    </html>
    '''

if __name__ == '__main__':
    app.run(debug=True, port=5000)
WEBEOF

echo "Created: web_interface.py - Web interface for chat"

# 2. REST API
cat > rest_api.py << 'APIEOF'
#!/usr/bin/env python3
"""
REST API for Userland chat system
"""
from flask import Flask, jsonify, request
import sqlite3
from datetime import datetime

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect('userland.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/api/users', methods=['GET'])
def get_users():
    conn = get_db()
    users = conn.execute('SELECT username, last_seen, is_online FROM users').fetchall()
    conn.close()
    return jsonify([dict(user) for user in users])

@app.route('/api/messages', methods=['GET'])
def get_messages():
    limit = request.args.get('limit', 50)
    conn = get_db()
    messages = conn.execute('''
        SELECT sender, recipient, content, timestamp 
        FROM messages 
        ORDER BY timestamp DESC 
        LIMIT ?
    ''', (limit,)).fetchall()
    conn.close()
    return jsonify([dict(msg) for msg in messages])

@app.route('/api/stats', methods=['GET'])
def get_stats():
    conn = get_db()
    
    total_messages = conn.execute('SELECT COUNT(*) FROM messages').fetchone()[0]
    total_users = conn.execute('SELECT COUNT(*) FROM users').fetchone()[0]
    online_users = conn.execute('SELECT COUNT(*) FROM users WHERE is_online = 1').fetchone()[0]
    
    # Hourly activity
    hourly = conn.execute('''
        SELECT strftime('%H', timestamp) as hour, COUNT(*) as count
        FROM messages 
        GROUP BY hour 
        ORDER BY hour
    ''').fetchall()
    
    conn.close()
    
    return jsonify({
        'total_messages': total_messages,
        'total_users': total_users,
        'online_users': online_users,
        'hourly_activity': [dict(h) for h in hourly]
    })

@app.route('/api/automation', methods=['POST'])
def create_automation():
    data = request.json
    conn = get_db()
    
    conn.execute('''
        INSERT INTO automation_rules (user, trigger_type, trigger_value, action_type, action_value)
        VALUES (?, ?, ?, ?, ?)
    ''', (data['user'], data['trigger_type'], data['trigger_value'], 
          data['action_type'], data['action_value']))
    
    conn.commit()
    conn.close()
    
    return jsonify({'status': 'success', 'message': 'Automation rule created'})

if __name__ == '__main__':
    app.run(debug=True, port=5001)
APIEOF

echo "Created: rest_api.py - REST API for chat system"

# 3. Advanced Automation Rules
cat > advanced_automation.py << 'AUTOEOF'
#!/usr/bin/env python3
"""
Advanced automation rules for Userland
"""
import asyncio
import json
import re
from datetime import datetime, timedelta

class AdvancedAutomation:
    """Advanced automation engine"""
    
    def __init__(self):
        self.rules = []
        self.scheduled_tasks = []
        
    def add_rule(self, rule):
        """Add an automation rule"""
        self.rules.append(rule)
        
    async def process_message(self, sender, message, message_time=None):
        """Process a message against all rules"""
        if message_time is None:
            message_time = datetime.now()
        
        results = []
        
        for rule in self.rules:
            if await self.evaluate_rule(rule, sender, message, message_time):
                action_result = await self.execute_action(rule['action'], sender, message)
                results.append({
                    'rule': rule['name'],
                    'triggered': True,
                    'action': action_result
                })
        
        return results
    
    async def evaluate_rule(self, rule, sender, message, message_time):
        """Evaluate if a rule should trigger"""
        conditions = rule.get('conditions', [])
        
        for condition in conditions:
            condition_type = condition['type']
            
            if condition_type == 'keyword':
                keywords = condition.get('keywords', [])
                for keyword in keywords:
                    if keyword.lower() in message.lower():
                        return True
                        
            elif condition_type == 'regex':
                pattern = condition.get('pattern', '')
                if re.search(pattern, message, re.IGNORECASE):
                    return True
                    
            elif condition_type == 'time_based':
                start = condition.get('start')
                end = condition.get('end')
                current = message_time.time()
                
                if start and end and start <= current <= end:
                    return True
                    
            elif condition_type == 'user_specific':
                users = condition.get('users', [])
                if sender in users:
                    return True
        
        return False
    
    async def execute_action(self, action, sender, message):
        """Execute automation action"""
        action_type = action['type']
        
        if action_type == 'auto_reply':
            reply = action.get('template', 'Auto-reply: {message}').format(
                sender=sender, message=message
            )
            return {'type': 'reply', 'content': reply}
            
        elif action_type == 'forward':
            target = action.get('target')
            forward_msg = f"[Forwarded from {sender}]: {message}"
            return {'type': 'forward', 'target': target, 'content': forward_msg}
            
        elif action_type == 'log':
            log_entry = f"{datetime.now()}: {sender} - {message}"
            return {'type': 'log', 'entry': log_entry}
            
        elif action_type == 'schedule':
            delay = action.get('delay', 0)
            scheduled_msg = action.get('message', message)
            
            async def scheduled_task():
                await asyncio.sleep(delay)
                return {'type': 'scheduled', 'content': scheduled_msg}
            
            task = asyncio.create_task(scheduled_task())
            self.scheduled_tasks.append(task)
            return {'type': 'scheduled', 'task_id': id(task)}
        
        return {'type': 'unknown'}

# Example usage
async def demo_advanced_automation():
    automation = AdvancedAutomation()
    
    # Rule 1: Auto-reply to greetings
    automation.add_rule({
        'name': 'Greeting Auto-Reply',
        'conditions': [
            {
                'type': 'keyword',
                'keywords': ['hello', 'hi ', 'hey ', 'good morning']
            }
        ],
        'action': {
            'type': 'auto_reply',
            'template': 'Hello {sender}! Thanks for your message: "{message}"'
        }
    })
    
    # Rule 2: Forward urgent messages
    automation.add_rule({
        'name': 'Urgent Message Forwarding',
        'conditions': [
            {
                'type': 'keyword',
                'keywords': ['urgent', 'emergency', 'asap', 'important']
            }
        ],
        'action': {
            'type': 'forward',
            'target': 'admin',
            'message': 'URGENT: {message}'
        }
    })
    
    # Test the automation
    test_messages = [
        ('Alice', 'Hello everyone!'),
        ('Bob', 'This is urgent! Please help!'),
        ('Charlie', 'Good morning team!'),
        ('David', 'Regular update here.')
    ]
    
    print("Testing advanced automation rules...")
    for sender, message in test_messages:
        results = await automation.process_message(sender, message)
        for result in results:
            if result['triggered']:
                print(f"  Rule '{result['rule']}' triggered!")
                print(f"  Action: {result['action']}")

if __name__ == '__main__':
    asyncio.run(demo_advanced_automation())
AUTOEOF

echo "Created: advanced_automation.py - Advanced automation engine"

# 4. Deployment script
cat > deploy.sh << 'DEPEOF'
#!/bin/bash

echo "Deploying Userland Chat System..."
echo ""

# Create directory structure
mkdir -p /opt/userland/{bin,config,logs,data}
mkdir -p /opt/userland/backups

# Copy files
cp production_server.py /opt/userland/bin/
cp prod_client.py /opt/userland/bin/
cp web_interface.py /opt/userland/bin/
cp rest_api.py /opt/userland/bin/
cp advanced_automation.py /opt/userland/bin/

# Create config
cat > /opt/userland/config/config.yaml << 'CONFIGEOF'
server:
  host: "0.0.0.0"
  port: 8765
  max_connections: 1000
  
database:
  path: "/opt/userland/data/userland.db"
  backup_interval: 3600  # 1 hour
  
logging:
  level: "INFO"
  file: "/opt/userland/logs/userland.log"
  max_size: 10485760  # 10MB
  
automation:
  auto_reply_enabled: true
  keyword_monitoring: true
  scheduled_messages: true
  
security:
  require_auth: true
  rate_limit: 10  # messages per second
CONFIGEOF

# Create service file
cat > /etc/systemd/system/userland.service << 'SERVICEEOF'
[Unit]
Description=Userland Real-time Chat Automation System
After=network.target

[Service]
Type=simple
User=userland
WorkingDirectory=/opt/userland
ExecStart=/usr/bin/python3 /opt/userland/bin/production_server.py
Restart=always
RestartSec=10
StandardOutput=journal
StandardError=journal

[Install]
WantedBy=multi-user.target
SERVICEEOF

# Create backup script
cat > /opt/userland/backup.sh << 'BACKUPEOF'
#!/bin/bash
BACKUP_DIR="/opt/userland/backups"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)
BACKUP_FILE="$BACKUP_DIR/userland_$TIMESTAMP.db"

echo "Backing up Userland database..."
sqlite3 /opt/userland/data/userland.db ".backup '$BACKUP_FILE'"
echo "Backup created: $BACKUP_FILE"

# Keep only last 7 days of backups
find $BACKUP_DIR -name "*.db" -mtime +7 -delete
echo "Old backups cleaned up"
BACKUPEOF

chmod +x /opt/userland/backup.sh

# Create README
cat > /opt/userland/README.md << 'READMEEOF'
# Userland Real-time Chat Automation System

## Overview
A production-ready real-time chat system with full automation capabilities.

## Features
- Real-time messaging without refreshing
- Automated message sequences
- Intelligent auto-reply system
- Database persistence (SQLite)
- Offline message delivery
- Web interface
- REST API
- Advanced automation rules

## Quick Start
1. Start server: `systemctl start userland`
2. Access web interface: http://localhost:5000
3. Use CLI client: `python3 /opt/userland/bin/prod_client.py YourName`

## Automation Examples
- Schedule messages to be sent later
- Auto-reply based on keywords
- Forward urgent messages automatically
- Monitor conversations for specific terms

## API Documentation
See REST API at http://localhost:5001/api/
READMEEOF

echo ""
echo "Deployment files created!"
echo ""
echo "To deploy:"
echo "1. sudo bash deploy.sh"
echo "2. sudo systemctl daemon-reload"
echo "3. sudo systemctl enable userland"
echo "4. sudo systemctl start userland"
echo ""
echo "System will be available at:"
echo "- Chat server: localhost:8765"
echo "- Web interface: http://localhost:5000"
echo "- REST API: http://localhost:5001/api/"
DEPEOF

chmod +x deploy.sh

echo ""
echo "Created: deploy.sh - Production deployment script"
echo ""
echo "=================================================="
echo "ENHANCEMENTS ADDED SUCCESSFULLY!"
echo "=================================================="
echo ""
echo "New features available:"
echo "1. web_interface.py - Web browser interface"
echo "2. rest_api.py - REST API for integration"
echo "3. advanced_automation.py - Advanced rules engine"
echo "4. deploy.sh - Production deployment script"
echo ""
echo "To test web interface: python3 web_interface.py"
echo "Then visit: http://localhost:5000"
