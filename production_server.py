#!/usr/bin/env python3
"""
Production-ready chat server with automation features
"""
import asyncio
import json
import sqlite3
import logging
import time
from datetime import datetime

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('userland_production.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class ProductionChatServer:
    """Enhanced server with production features"""
    
    def __init__(self, host='127.0.0.1', port=8765):
        self.host = host
        self.port = port
        self.clients = {}
        self.client_names = {}
        self.setup_database()
        
    def setup_database(self):
        """Setup SQLite database for persistence"""
        self.db = sqlite3.connect('userland.db', check_same_thread=False)
        cursor = self.db.cursor()
        
        # Create tables
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                sender TEXT NOT NULL,
                recipient TEXT,
                content TEXT NOT NULL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                delivered BOOLEAN DEFAULT 0
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                last_seen DATETIME,
                is_online BOOLEAN DEFAULT 0
            )
        ''')
        
        self.db.commit()
        logger.info("Database initialized")
    
    async def handle_client(self, reader, writer):
        """Enhanced client handler with persistence"""
        addr = writer.get_extra_info('peername')
        logger.info(f"New connection from {addr}")
        
        try:
            # Authentication
            client_name = await self.authenticate_client(reader, writer)
            if not client_name:
                return
            
            # Store connection
            self.clients[client_name] = writer
            self.client_names[writer] = client_name
            
            # Update user status
            self.update_user_status(client_name, True)
            
            # Send pending messages
            await self.send_pending_messages(client_name, writer)
            
            # Notify others
            await self.broadcast({
                "type": "user_online",
                "user": client_name,
                "timestamp": time.time()
            }, exclude=writer)
            
            # Main message loop
            await self.message_loop(client_name, reader, writer)
            
        except Exception as e:
            logger.error(f"Error handling client: {e}")
        finally:
            await self.cleanup_client(writer, client_name)
    
    async def authenticate_client(self, reader, writer):
        """Simple authentication"""
        welcome = json.dumps({
            "type": "auth",
            "message": "Enter username:"
        })
        writer.write((welcome + '\n').encode())
        await writer.drain()
        
        data = await reader.readline()
        if not data:
            return None
        
        username = data.decode().strip()
        
        # Update or create user
        cursor = self.db.cursor()
        cursor.execute('''
            INSERT OR REPLACE INTO users (username, last_seen, is_online)
            VALUES (?, ?, ?)
        ''', (username, datetime.now(), 1))
        self.db.commit()
        
        success = json.dumps({
            "type": "success",
            "message": f"Welcome {username}!"
        })
        writer.write((success + '\n').encode())
        await writer.drain()
        
        return username
    
    async def send_pending_messages(self, username, writer):
        """Send messages that were received while user was offline"""
        cursor = self.db.cursor()
        cursor.execute('''
            SELECT sender, content, timestamp 
            FROM messages 
            WHERE recipient = ? AND delivered = 0
            ORDER BY timestamp
        ''', (username,))
        
        pending = cursor.fetchall()
        
        for sender, content, timestamp in pending:
            message = json.dumps({
                "type": "pending_message",
                "from": sender,
                "content": content,
                "timestamp": timestamp
            })
            writer.write((message + '\n').encode())
            await writer.drain()
            
            # Mark as delivered
            cursor.execute(
                "UPDATE messages SET delivered = 1 WHERE sender = ? AND content = ? AND recipient = ?",
                (sender, content, username)
            )
        
        self.db.commit()
        
        if pending:
            logger.info(f"Sent {len(pending)} pending messages to {username}")
    
    async def message_loop(self, username, reader, writer):
        """Main message processing loop"""
        while True:
            data = await reader.readline()
            if not data:
                break
            
            message = data.decode().strip()
            
            # Check for commands
            if message.startswith('/'):
                await self.handle_command(username, message, writer)
            else:
                # Process regular message
                await self.process_message(username, message, writer)
    
    async def process_message(self, sender, message, writer):
        """Process and store messages"""
        # Check if it's a private message (starts with @)
        if message.startswith('@'):
            parts = message.split(' ', 1)
            if len(parts) > 1:
                recipient = parts[0][1:]  # Remove @
                content = parts[1]
                
                # Store in database
                cursor = self.db.cursor()
                cursor.execute('''
                    INSERT INTO messages (sender, recipient, content, timestamp, delivered)
                    VALUES (?, ?, ?, ?, ?)
                ''', (sender, recipient, content, datetime.now(), 0))
                self.db.commit()
                
                # Send to recipient if online
                if recipient in self.clients:
                    private_msg = json.dumps({
                        "type": "private",
                        "from": sender,
                        "content": content,
                        "timestamp": time.time()
                    })
                    self.clients[recipient].write((private_msg + '\n').encode())
                    await self.clients[recipient].drain()
                    
                    # Mark as delivered
                    cursor.execute('''
                        UPDATE messages SET delivered = 1 
                        WHERE sender = ? AND content = ? AND recipient = ?
                    ''', (sender, content, recipient))
                    self.db.commit()
                    
                    # Confirm to sender
                    confirm = json.dumps({
                        "type": "system",
                        "message": f"Message delivered to {recipient}"
                    })
                else:
                    confirm = json.dumps({
                        "type": "system",
                        "message": f"Message queued for {recipient} (offline)"
                    })
                
                writer.write((confirm + '\n').encode())
                await writer.drain()
                return
        
        # Broadcast public message
        msg_data = {
            "type": "message",
            "sender": sender,
            "content": message,
            "timestamp": time.time()
        }
        
        await self.broadcast(msg_data, exclude=writer)
        
        # Store in database
        cursor = self.db.cursor()
        cursor.execute('''
            INSERT INTO messages (sender, content, timestamp)
            VALUES (?, ?, ?)
        ''', (sender, message, datetime.now()))
        self.db.commit()
    
    async def handle_command(self, username, command, writer):
        """Handle chat commands"""
        if command == '/help':
            help_text = '''Commands:
/help - Show this help
/list - List online users
/stats - Show chat statistics
/history [count] - Show message history
@username message - Send private message'''
            writer.write((json.dumps({"type": "help", "content": help_text}) + '\n').encode())
            await writer.drain()
        
        elif command == '/list':
            online_users = list(self.clients.keys())
            writer.write((json.dumps({
                "type": "user_list",
                "users": online_users,
                "count": len(online_users)
            }) + '\n').encode())
            await writer.drain()
        
        elif command == '/stats':
            cursor = self.db.cursor()
            cursor.execute("SELECT COUNT(*) FROM messages")
            total_msgs = cursor.fetchone()[0]
            
            cursor.execute("SELECT COUNT(*) FROM users")
            total_users = cursor.fetchone()[0]
            
            cursor.execute("SELECT COUNT(*) FROM users WHERE is_online = 1")
            online_users = cursor.fetchone()[0]
            
            stats = json.dumps({
                "type": "stats",
                "total_messages": total_msgs,
                "total_users": total_users,
                "online_users": online_users
            })
            writer.write((stats + '\n').encode())
            await writer.drain()
        
        elif command.startswith('/history'):
            parts = command.split(' ')
            limit = 10
            if len(parts) > 1:
                try:
                    limit = int(parts[1])
                except:
                    pass
            
            cursor = self.db.cursor()
            cursor.execute('''
                SELECT sender, content, timestamp 
                FROM messages 
                WHERE recipient IS NULL 
                ORDER BY timestamp DESC 
                LIMIT ?
            ''', (limit,))
            
            history = cursor.fetchall()
            
            history_list = []
            for sender, content, timestamp in reversed(history):
                history_list.append(f"[{timestamp}] {sender}: {content}")
            
            history_text = "\n".join(history_list) if history_list else "No history"
            
            writer.write((json.dumps({
                "type": "history",
                "content": history_text
            }) + '\n').encode())
            await writer.drain()
    
    async def broadcast(self, message, exclude=None):
        """Broadcast message to all clients"""
        json_msg = json.dumps(message)
        disconnected = []
        
        for client_name, client_writer in self.clients.items():
            if client_writer == exclude:
                continue
            
            try:
                client_writer.write((json_msg + '\n').encode())
                await client_writer.drain()
            except:
                disconnected.append(client_name)
        
        # Clean up disconnected clients
        for client_name in disconnected:
            await self.cleanup_client(self.clients[client_name], client_name)
    
    def update_user_status(self, username, is_online):
        """Update user online status"""
        cursor = self.db.cursor()
        cursor.execute(
            "UPDATE users SET is_online = ?, last_seen = ? WHERE username = ?",
            (1 if is_online else 0, datetime.now(), username)
        )
        self.db.commit()
    
    async def cleanup_client(self, writer, username):
        """Clean up disconnected client"""
        if writer in self.client_names:
            del self.client_names[writer]
        
        if username in self.clients:
            del self.clients[username]
            
            # Update user status
            self.update_user_status(username, False)
            
            logger.info(f"Client disconnected: {username}")
            
            # Notify others
            await self.broadcast({
                "type": "user_offline",
                "user": username,
                "timestamp": time.time()
            })
        
        try:
            writer.close()
            await writer.wait_closed()
        except:
            pass
    
    async def run(self):
        """Start the production server"""
        server = await asyncio.start_server(
            self.handle_client,
            self.host,
            self.port
        )
        
        logger.info(f"Production Chat Server running on {self.host}:{self.port}")
        logger.info("Features: Authentication, Database, Offline Messaging")
        
        async with server:
            await server.serve_forever()

async def main():
    server = ProductionChatServer()
    await server.run()

if __name__ == "__main__":
    asyncio.run(main())
