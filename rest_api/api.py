#!/usr/bin/env python3
"""
REST API for Userland chat system
"""
from flask import Flask, jsonify, request
from flask_cors import CORS
import sqlite3
import json
from datetime import datetime

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

def get_db_connection():
    """Create database connection"""
    conn = sqlite3.connect('userland.db', check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    """API Home"""
    return jsonify({
        'name': 'Userland Chat API',
        'version': '1.0.0',
        'endpoints': {
            '/api/users': 'GET - List all users',
            '/api/users/<username>': 'GET - Get user details',
            '/api/messages': 'GET - List messages',
            '/api/messages/send': 'POST - Send message',
            '/api/stats': 'GET - Get statistics',
            '/api/automation': 'GET/POST - Automation rules',
            '/api/health': 'GET - Health check'
        }
    })

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    try:
        conn = get_db_connection()
        conn.execute('SELECT 1')
        conn.close()
        
        return jsonify({
            'status': 'healthy',
            'timestamp': datetime.now().isoformat(),
            'service': 'userland-chat-api'
        }), 200
    except Exception as e:
        return jsonify({
            'status': 'unhealthy',
            'error': str(e),
            'timestamp': datetime.now().isoformat()
        }), 500

@app.route('/api/users', methods=['GET'])
def get_users():
    """Get all users"""
    conn = get_db_connection()
    
    users = conn.execute('''
        SELECT username, last_seen, is_online,
               (SELECT COUNT(*) FROM messages WHERE sender = users.username) as message_count
        FROM users
        ORDER BY last_seen DESC
    ''').fetchall()
    
    conn.close()
    
    return jsonify([{
        'username': user['username'],
        'last_seen': user['last_seen'],
        'is_online': bool(user['is_online']),
        'message_count': user['message_count']
    } for user in users])

@app.route('/api/users/<username>', methods=['GET'])
def get_user(username):
    """Get specific user details"""
    conn = get_db_connection()
    
    user = conn.execute('''
        SELECT username, last_seen, is_online
        FROM users
        WHERE username = ?
    ''', (username,)).fetchone()
    
    if not user:
        conn.close()
        return jsonify({'error': 'User not found'}), 404
    
    # Get user's recent messages
    messages = conn.execute('''
        SELECT content, timestamp, recipient
        FROM messages
        WHERE sender = ?
        ORDER BY timestamp DESC
        LIMIT 10
    ''', (username,)).fetchall()
    
    conn.close()
    
    return jsonify({
        'username': user['username'],
        'last_seen': user['last_seen'],
        'is_online': bool(user['is_online']),
        'recent_messages': [{
            'content': msg['content'],
            'timestamp': msg['timestamp'],
            'is_private': bool(msg['recipient'])
        } for msg in messages]
    })

@app.route('/api/messages', methods=['GET'])
def get_messages():
    """Get messages with filtering"""
    limit = request.args.get('limit', 50)
    offset = request.args.get('offset', 0)
    sender = request.args.get('sender')
    recipient = request.args.get('recipient')
    
    conn = get_db_connection()
    
    query = '''
        SELECT sender, recipient, content, timestamp, delivered
        FROM messages
        WHERE 1=1
    '''
    params = []
    
    if sender:
        query += ' AND sender = ?'
        params.append(sender)
    
    if recipient:
        query += ' AND recipient = ?'
        params.append(recipient)
    
    query += ' ORDER BY timestamp DESC LIMIT ? OFFSET ?'
    params.extend([limit, offset])
    
    messages = conn.execute(query, params).fetchall()
    
    conn.close()
    
    return jsonify([{
        'sender': msg['sender'],
        'recipient': msg['recipient'],
        'content': msg['content'],
        'timestamp': msg['timestamp'],
        'delivered': bool(msg['delivered']),
        'type': 'private' if msg['recipient'] else 'public'
    } for msg in messages])

@app.route('/api/messages/send', methods=['POST'])
def send_message():
    """Send a message via API"""
    data = request.json
    
    if not data or 'sender' not in data or 'content' not in data:
        return jsonify({'error': 'Missing required fields'}), 400
    
    sender = data['sender']
    content = data['content']
    recipient = data.get('recipient')
    
    conn = get_db_connection()
    
    try:
        # Store message
        conn.execute('''
            INSERT INTO messages (sender, recipient, content, timestamp, delivered)
            VALUES (?, ?, ?, ?, ?)
        ''', (sender, recipient, content, datetime.now(), 0 if recipient else 1))
        
        # Update user last seen
        conn.execute('''
            UPDATE users 
            SET last_seen = ?, is_online = 1 
            WHERE username = ?
        ''', (datetime.now(), sender))
        
        conn.commit()
        
        message_id = conn.execute('SELECT last_insert_rowid()').fetchone()[0]
        
        conn.close()
        
        return jsonify({
            'status': 'success',
            'message_id': message_id,
            'queued_for_delivery': bool(recipient)
        }), 201
        
    except Exception as e:
        conn.close()
        return jsonify({'error': str(e)}), 500

@app.route('/api/stats', methods=['GET'])
def get_statistics():
    """Get system statistics"""
    conn = get_db_connection()
    
    # Basic stats
    total_messages = conn.execute('SELECT COUNT(*) FROM messages').fetchone()[0]
    total_users = conn.execute('SELECT COUNT(*) FROM users').fetchone()[0]
    online_users = conn.execute('SELECT COUNT(*) FROM users WHERE is_online = 1').fetchone()[0]
    
    # Daily message count
    daily_stats = conn.execute('''
        SELECT DATE(timestamp) as date, COUNT(*) as count
        FROM messages
        GROUP BY DATE(timestamp)
        ORDER BY date DESC
        LIMIT 7
    ''').fetchall()
    
    # Most active users
    active_users = conn.execute('''
        SELECT sender, COUNT(*) as message_count
        FROM messages
        GROUP BY sender
        ORDER BY message_count DESC
        LIMIT 10
    ''').fetchall()
    
    # Message types
    public_messages = conn.execute('SELECT COUNT(*) FROM messages WHERE recipient IS NULL').fetchone()[0]
    private_messages = conn.execute('SELECT COUNT(*) FROM messages WHERE recipient IS NOT NULL').fetchone()[0]
    
    conn.close()
    
    return jsonify({
        'totals': {
            'messages': total_messages,
            'users': total_users,
            'online_users': online_users
        },
        'message_types': {
            'public': public_messages,
            'private': private_messages
        },
        'daily_activity': [{
            'date': stat['date'],
            'count': stat['count']
        } for stat in daily_stats],
        'most_active_users': [{
            'username': user['sender'],
            'message_count': user['message_count']
        } for user in active_users]
    })

@app.route('/api/automation', methods=['GET', 'POST'])
def automation_rules():
    """Manage automation rules"""
    if request.method == 'GET':
        # Return predefined automation rules for demo
        return jsonify({
            'rules': [
                {
                    'id': 1,
                    'name': 'Greeting Auto-Reply',
                    'description': 'Automatically responds to greetings',
                    'trigger': {'type': 'keyword', 'values': ['hello', 'hi', 'hey']},
                    'action': {'type': 'reply', 'template': 'Hello {sender}! How can I help?'},
                    'enabled': True
                },
                {
                    'id': 2,
                    'name': 'Urgent Alert',
                    'description': 'Forwards urgent messages to admin',
                    'trigger': {'type': 'keyword', 'values': ['urgent', 'emergency', 'asap']},
                    'action': {'type': 'forward', 'target': 'admin'},
                    'enabled': True
                },
                {
                    'id': 3,
                    'name': 'Offline Queue',
                    'description': 'Stores messages for offline users',
                    'trigger': {'type': 'always'},
                    'action': {'type': 'queue'},
                    'enabled': True
                }
            ]
        })
    
    elif request.method == 'POST':
        # Create new automation rule (demo - not actually stored)
        data = request.json
        
        if not data or 'name' not in data:
            return jsonify({'error': 'Missing rule name'}), 400
        
        return jsonify({
            'status': 'success',
            'message': 'Rule created (demo - not persisted)',
            'rule': data
        }), 201

if __name__ == '__main__':
    print("Starting Userland REST API...")
    print("API available at: http://localhost:5001")
    print("Try: curl http://localhost:5001/api/stats")
    app.run(debug=True, port=5001)
