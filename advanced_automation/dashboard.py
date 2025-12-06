#!/usr/bin/env python3
"""
Advanced Automation Dashboard for Userland
"""
import json
import sqlite3
from datetime import datetime, timedelta
import asyncio
import websockets
from typing import Dict, List, Any
import threading
import time

class AutomationDashboard:
    """Dashboard for monitoring and controlling automation"""
    
    def __init__(self):
        self.connections = {}
        self.metrics = {
            'messages_processed': 0,
            'automations_triggered': 0,
            'users_online': 0,
            'response_time_avg': 0,
            'uptime': 0
        }
        self.start_time = datetime.now()
        
    def get_system_metrics(self) -> Dict[str, Any]:
        """Get current system metrics"""
        conn = sqlite3.connect('userland.db', check_same_thread=False)
        
        # Get real metrics from database
        total_messages = conn.execute('SELECT COUNT(*) FROM messages').fetchone()[0]
        total_users = conn.execute('SELECT COUNT(*) FROM users').fetchone()[0]
        online_users = conn.execute('SELECT COUNT(*) FROM users WHERE is_online = 1').fetchone()[0]
        
        # Calculate uptime
        uptime = (datetime.now() - self.start_time).total_seconds()
        
        conn.close()
        
        return {
            'timestamp': datetime.now().isoformat(),
            'messages': {
                'total': total_messages,
                'today': self.get_today_message_count(),
                'hourly_rate': self.get_hourly_message_rate()
            },
            'users': {
                'total': total_users,
                'online': online_users,
                'active_today': self.get_active_users_today()
            },
            'system': {
                'uptime': uptime,
                'connections': len(self.connections),
                'status': 'healthy'
            },
            'automation': {
                'rules_active': 3,  # Demo value
                'triggers_today': self.metrics['automations_triggered'],
                'avg_response_time': '0.5s'  # Demo value
            }
        }
    
    def get_today_message_count(self) -> int:
        """Get messages sent today"""
        conn = sqlite3.connect('userland.db', check_same_thread=False)
        today = datetime.now().date()
        
        count = conn.execute('''
            SELECT COUNT(*) 
            FROM messages 
            WHERE DATE(timestamp) = ?
        ''', (today,)).fetchone()[0]
        
        conn.close()
        return count
    
    def get_hourly_message_rate(self) -> float:
        """Get average messages per hour"""
        conn = sqlite3.connect('userland.db', check_same_thread=False)
        
        # Get messages from last 24 hours
        day_ago = datetime.now() - timedelta(days=1)
        
        count = conn.execute('''
            SELECT COUNT(*) 
            FROM messages 
            WHERE timestamp > ?
        ''', (day_ago,)).fetchone()[0]
        
        conn.close()
        
        return count / 24  # Average per hour
    
    def get_active_users_today(self) -> int:
        """Get number of users active today"""
        conn = sqlite3.connect('userland.db', check_same_thread=False)
        today = datetime.now().date()
        
        count = conn.execute('''
            SELECT COUNT(DISTINCT sender) 
            FROM messages 
            WHERE DATE(timestamp) = ?
        ''', (today,)).fetchone()[0]
        
        conn.close()
        return count
    
    def get_automation_analytics(self) -> Dict[str, Any]:
        """Get analytics for automation performance"""
        # This is a demo - in production, you'd track actual automation triggers
        return {
            'top_triggers': [
                {'keyword': 'hello', 'count': 42},
                {'keyword': 'help', 'count': 23},
                {'keyword': 'urgent', 'count': 15},
                {'keyword': 'thanks', 'count': 12},
                {'keyword': 'bye', 'count': 8}
            ],
            'response_times': {
                'average': '0.5s',
                'p95': '1.2s',
                'p99': '2.5s'
            },
            'success_rate': 99.8,
            'rules': [
                {
                    'name': 'Greeting Auto-Reply',
                    'enabled': True,
                    'triggers_today': 28,
                    'success_rate': 100
                },
                {
                    'name': 'Urgent Alert',
                    'enabled': True,
                    'triggers_today': 5,
                    'success_rate': 100
                },
                {
                    'name': 'Offline Queue',
                    'enabled': True,
                    'triggers_today': 17,
                    'success_rate': 100
                }
            ]
        }
    
    def get_recent_activity(self, limit: int = 20) -> List[Dict[str, Any]]:
        """Get recent chat activity"""
        conn = sqlite3.connect('userland.db', check_same_thread=False)
        
        activities = conn.execute('''
            SELECT 
                m.sender,
                m.recipient,
                m.content,
                m.timestamp,
                u.is_online as sender_online
            FROM messages m
            LEFT JOIN users u ON m.sender = u.username
            ORDER BY m.timestamp DESC
            LIMIT ?
        ''', (limit,)).fetchall()
        
        conn.close()
        
        return [{
            'id': i,
            'sender': act[0],
            'recipient': act[1],
            'content': act[2],
            'timestamp': act[3],
            'type': 'private' if act[1] else 'public',
            'sender_online': bool(act[4])
        } for i, act in enumerate(activities)]
    
    async def websocket_handler(self, websocket, path):
        """Handle WebSocket connections for real-time dashboard updates"""
        client_id = id(websocket)
        self.connections[client_id] = websocket
        
        try:
            await websocket.send(json.dumps({
                'type': 'welcome',
                'message': 'Connected to Automation Dashboard',
                'client_id': client_id
            }))
            
            # Send initial data
            await self.send_system_metrics(websocket)
            await self.send_automation_analytics(websocket)
            
            # Keep connection alive and send updates
            while True:
                # Wait for any message (could be used for controls)
                try:
                    message = await asyncio.wait_for(websocket.recv(), timeout=1.0)
                    data = json.loads(message)
                    await self.handle_client_message(websocket, data)
                except asyncio.TimeoutError:
                    # Send periodic updates
                    await self.send_system_metrics(websocket)
                    await asyncio.sleep(5)  # Update every 5 seconds
                    
        except websockets.exceptions.ConnectionClosed:
            pass
        finally:
            if client_id in self.connections:
                del self.connections[client_id]
    
    async def send_system_metrics(self, websocket):
        """Send current system metrics"""
        metrics = self.get_system_metrics()
        await websocket.send(json.dumps({
            'type': 'metrics',
            'data': metrics,
            'timestamp': datetime.now().isoformat()
        }))
    
    async def send_automation_analytics(self, websocket):
        """Send automation analytics"""
        analytics = self.get_automation_analytics()
        await websocket.send(json.dumps({
            'type': 'analytics',
            'data': analytics,
            'timestamp': datetime.now().isoformat()
        }))
    
    async def handle_client_message(self, websocket, data):
        """Handle messages from dashboard clients"""
        message_type = data.get('type')
        
        if message_type == 'get_activity':
            activity = self.get_recent_activity(data.get('limit', 20))
            await websocket.send(json.dumps({
                'type': 'activity',
                'data': activity
            }))
        
        elif message_type == 'toggle_automation':
            # In production, this would toggle actual automation rules
            rule_id = data.get('rule_id')
            enabled = data.get('enabled', True)
            
            await websocket.send(json.dumps({
                'type': 'automation_toggled',
                'rule_id': rule_id,
                'enabled': enabled,
                'message': f"Rule {rule_id} {'enabled' if enabled else 'disabled'}"
            }))
        
        elif message_type == 'send_test_message':
            # Demo: simulate sending a test message
            test_message = data.get('message', 'Test message from dashboard')
            
            # Simulate automation trigger
            self.metrics['automations_triggered'] += 1
            
            await websocket.send(json.dumps({
                'type': 'test_message_result',
                'success': True,
                'message': f"Test message processed: '{test_message}'",
                'automation_triggered': True
            }))

def run_dashboard_server():
    """Run the dashboard WebSocket server"""
    dashboard = AutomationDashboard()
    
    async def handler(websocket, path):
        await dashboard.websocket_handler(websocket, path)
    
    start_server = websockets.serve(handler, "localhost", 8766)
    
    print("Automation Dashboard WebSocket server starting on ws://localhost:8766")
    return start_server

def run_dashboard_web():
    """Run dashboard web interface"""
    from flask import Flask, render_template_string
    
    app = Flask(__name__)
    
    DASHBOARD_HTML = '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Userland Automation Dashboard</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 0; padding: 20px; background: #f5f5f5; }
            .container { max-width: 1400px; margin: 0 auto; }
            .header { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 30px; border-radius: 10px; margin-bottom: 20px; }
            .header h1 { margin: 0; }
            .header .subtitle { opacity: 0.9; margin-top: 5px; }
            
            .metrics-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 20px; margin-bottom: 20px; }
            .metric-card { background: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }
            .metric-value { font-size: 2em; font-weight: bold; color: #667eea; }
            .metric-label { color: #666; margin-top: 5px; }
            .metric-change { font-size: 0.9em; margin-top: 5px; }
            .metric-change.positive { color: #10b981; }
            .metric-change.negative { color: #ef4444; }
            
            .section { background: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); margin-bottom: 20px; }
            .section h2 { margin-top: 0; color: #333; border-bottom: 2px solid #667eea; padding-bottom: 10px; }
            
            .automation-rules { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 15px; }
            .rule-card { border: 1px solid #e5e7eb; border-radius: 6px; padding: 15px; }
            .rule-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px; }
            .rule-title { font-weight: bold; color: #333; }
            .rule-status { padding: 3px 8px; border-radius: 12px; font-size: 0.8em; }
            .rule-status.active { background: #d1fae5; color: #065f46; }
            .rule-status.inactive { background: #fee2e2; color: #991b1b; }
            .rule-description { color: #666; font-size: 0.9em; margin-bottom: 10px; }
            .rule-stats { display: flex; justify-content: space-between; font-size: 0.8em; color: #888; }
            
            .activity-list { max-height: 400px; overflow-y: auto; }
            .activity-item { padding: 10px; border-bottom: 1px solid #e5e7eb; }
            .activity-item:last-child { border-bottom: none; }
            .activity-user { font-weight: bold; color: #667eea; }
            .activity-message { margin: 5px 0; }
            .activity-time { font-size: 0.8em; color: #888; }
            .activity-type { display: inline-block; padding: 2px 6px; border-radius: 4px; font-size: 0.7em; margin-left: 5px; }
            .activity-type.public { background: #dbeafe; color: #1e40af; }
            .activity-type.private { background: #fce7f3; color: #9d174d; }
            
            .controls { display: flex; gap: 10px; margin-top: 15px; }
            .btn { padding: 8px 16px; border: none; border-radius: 4px; cursor: pointer; font-weight: bold; }
            .btn-primary { background: #667eea; color: white; }
            .btn-success { background: #10b981; color: white; }
            .btn-danger { background: #ef4444; color: white; }
            
            .connection-status { display: inline-block; width: 10px; height: 10px; border-radius: 50%; margin-right: 5px; }
            .connection-status.connected { background: #10b981; }
            .connection-status.disconnected { background: #ef4444; }
            
            #logOutput { background: #1e1e1e; color: #f5f5f5; padding: 15px; border-radius: 5px; font-family: monospace; font-size: 0.9em; height: 200px; overflow-y: auto; margin-top: 10px; }
            .log-entry { margin: 2px 0; }
            .log-entry.info { color: #60a5fa; }
            .log-entry.success { color: #34d399; }
            .log-entry.warning { color: #fbbf24; }
            .log-entry.error { color: #f87171; }
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1>Userland Automation Dashboard</h1>
                <div class="subtitle">Real-time monitoring and control of chat automation system</div>
                <div style="margin-top: 15px;">
                    <span id="connectionStatus" class="connection-status disconnected"></span>
                    <span id="connectionText">Connecting to dashboard server...</span>
                </div>
            </div>
            
            <div class="metrics-grid" id="metricsGrid">
                <!-- Metrics will be populated by JavaScript -->
                <div class="metric-card">
                    <div class="metric-value">--</div>
                    <div class="metric-label">Total Messages</div>
                </div>
                <div class="metric-card">
                    <div class="metric-value">--</div>
                    <div class="metric-label">Online Users</div>
                </div>
                <div class="metric-card">
                    <div class="metric-value">--</div>
                    <div class="metric-label">Automation Triggers</div>
                </div>
                <div class="metric-card">
                    <div class="metric-value">--</div>
                    <div class="metric-label">System Uptime</div>
                </div>
            </div>
            
            <div class="section">
                <h2>Automation Rules</h2>
                <div class="automation-rules" id="automationRules">
                    <!-- Rules will be populated by JavaScript -->
                </div>
                
                <div class="controls">
                    <button class="btn btn-primary" onclick="sendTestMessage()">Send Test Message</button>
                    <input type="text" id="testMessage" placeholder="Test message content" style="flex: 1; padding: 8px; border: 1px solid #ccc; border-radius: 4px;">
                </div>
            </div>
            
            <div class="section">
                <h2>Recent Activity</h2>
                <div class="activity-list" id="activityList">
                    <!-- Activity will be populated by JavaScript -->
                </div>
                <div class="controls">
                    <button class="btn btn-primary" onclick="loadMoreActivity()">Load More</button>
                    <button class="btn" onclick="refreshActivity()">Refresh</button>
                </div>
            </div>
            
            <div class="section">
                <h2>System Log</h2>
                <div id="logOutput"></div>
                <div class="controls">
                    <button class="btn" onclick="clearLog()">Clear Log</button>
                </div>
            </div>
        </div>
        
        <script>
            let ws = null;
            let activityLimit = 20;
            
            function connectWebSocket() {
                ws = new WebSocket('ws://localhost:8766');
                
                ws.onopen = () => {
                    updateConnectionStatus(true);
                    addLog('Connected to dashboard server', 'success');
                };
                
                ws.onmessage = (event) => {
                    try {
                        const data = JSON.parse(event.data);
                        handleDashboardMessage(data);
                    } catch (e) {
                        console.error('Error parsing message:', e);
                        addLog('Error parsing message: ' + e.message, 'error');
                    }
                };
                
                ws.onclose = () => {
                    updateConnectionStatus(false);
                    addLog('Disconnected from dashboard server', 'warning');
                    // Try to reconnect after 3 seconds
                    setTimeout(connectWebSocket, 3000);
                };
                
                ws.onerror = (error) => {
                    addLog('WebSocket error: ' + error, 'error');
                };
            }
            
            function updateConnectionStatus(connected) {
                const statusElement = document.getElementById('connectionStatus');
                const textElement = document.getElementById('connectionText');
                
                if (connected) {
                    statusElement.className = 'connection-status connected';
                    textElement.textContent = 'Connected to dashboard server';
                } else {
                    statusElement.className = 'connection-status disconnected';
                    textElement.textContent = 'Disconnected - attempting to reconnect...';
                }
            }
            
            function handleDashboardMessage(data) {
                switch(data.type) {
                    case 'welcome':
                        addLog('Server: ' + data.message, 'info');
                        break;
                        
                    case 'metrics':
                        updateMetrics(data.data);
                        break;
                        
                    case 'analytics':
                        updateAutomationRules(data.data.rules);
                        break;
                        
                    case 'activity':
                        updateActivity(data.data);
                        break;
                        
                    case 'test_message_result':
                        addLog('Test message: ' + data.message, 'success');
                        break;
                        
                    case 'automation_toggled':
                        addLog('Automation rule updated: ' + data.message, 'info');
                        break;
                        
                    default:
                        console.log('Unhandled message type:', data.type);
                }
            }
            
            function updateMetrics(metrics) {
                // Update metric cards
                const metricsGrid = document.getElementById('metricsGrid');
                metricsGrid.innerHTML = '';
                
                const metricCards = [
                    {
                        label: 'Total Messages',
                        value: metrics.messages.total.toLocaleString(),
                        change: '+12%'
                    },
                    {
                        label: 'Online Users',
                        value: metrics.users.online,
                        change: metrics.users.online > 0 ? 'online' : 'offline'
                    },
                    {
                        label: 'Automation Triggers',
                        value: metrics.automation.triggers_today,
                        change: 'today'
                    },
                    {
                        label: 'System Uptime',
                        value: formatUptime(metrics.system.uptime),
                        change: 'running'
                    },
                    {
                        label: 'Messages Today',
                        value: metrics.messages.today,
                        change: 'today'
                    },
                    {
                        label: 'Active Connections',
                        value: metrics.system.connections,
                        change: 'active'
                    }
                ];
                
                metricCards.forEach(metric => {
                    const card = document.createElement('div');
                    card.className = 'metric-card';
                    card.innerHTML = `
                        <div class="metric-value">${metric.value}</div>
                        <div class="metric-label">${metric.label}</div>
                        <div class="metric-change ${metric.change.includes('+') ? 'positive' : ''}">
                            ${metric.change}
                        </div>
                    `;
                    metricsGrid.appendChild(card);
                });
            }
            
            function formatUptime(seconds) {
                const hours = Math.floor(seconds / 3600);
                const minutes = Math.floor((seconds % 3600) / 60);
                return `${hours}h ${minutes}m`;
            }
            
            function updateAutomationRules(rules) {
                const rulesContainer = document.getElementById('automationRules');
                rulesContainer.innerHTML = '';
                
                rules.forEach(rule => {
                    const ruleCard = document.createElement('div');
                    ruleCard.className = 'rule-card';
                    ruleCard.innerHTML = `
                        <div class="rule-header">
                            <div class="rule-title">${rule.name}</div>
                            <div class="rule-status ${rule.enabled ? 'active' : 'inactive'}">
                                ${rule.enabled ? 'ACTIVE' : 'INACTIVE'}
                            </div>
                        </div>
                        <div class="rule-description">
                            Success rate: ${rule.success_rate}% | Triggers today: ${rule.triggers_today}
                        </div>
                        <div class="rule-stats">
                            <div>${rule.description || 'No description'}</div>
                        </div>
                        <div class="controls" style="margin-top: 10px;">
                            <button class="btn ${rule.enabled ? 'btn-danger' : 'btn-success'}" 
                                    onclick="toggleAutomation(${rule.id}, ${!rule.enabled})">
                                ${rule.enabled ? 'Disable' : 'Enable'}
                            </button>
                        </div>
                    `;
                    rulesContainer.appendChild(ruleCard);
                });
            }
            
            function updateActivity(activities) {
                const activityList = document.getElementById('activityList');
                
                if (activities.length === 0) {
                    activityList.innerHTML = '<div class="activity-item">No recent activity</div>';
                    return;
                }
                
                activities.forEach(activity => {
                    const item = document.createElement('div');
                    item.className = 'activity-item';
                    
                    const time = new Date(activity.timestamp).toLocaleTimeString();
                    const typeClass = activity.type === 'private' ? 'private' : 'public';
                    const typeLabel = activity.type === 'private' ? 'PRIVATE' : 'PUBLIC';
                    
                    item.innerHTML = `
                        <div>
                            <span class="activity-user">${activity.sender}</span>
                            ${activity.recipient ? `→ <span class="activity-user">${activity.recipient}</span>` : ''}
                            <span class="activity-type ${typeClass}">${typeLabel}</span>
                        </div>
                        <div class="activity-message">${activity.content}</div>
                        <div class="activity-time">${time}</div>
                    `;
                    
                    activityList.appendChild(item);
                });
            }
            
            function sendTestMessage() {
                if (!ws || ws.readyState !== WebSocket.OPEN) {
                    addLog('Not connected to dashboard server', 'error');
                    return;
                }
                
                const testMessage = document.getElementById('testMessage').value || 'Test automation';
                
                ws.send(JSON.stringify({
                    type: 'send_test_message',
                    message: testMessage
                }));
                
                addLog(`Sent test message: "${testMessage}"`, 'info');
                document.getElementById('testMessage').value = '';
            }
            
            function toggleAutomation(ruleId, enabled) {
                if (!ws || ws.readyState !== WebSocket.OPEN) {
                    addLog('Not connected to dashboard server', 'error');
                    return;
                }
                
                ws.send(JSON.stringify({
                    type: 'toggle_automation',
                    rule_id: ruleId,
                    enabled: enabled
                }));
                
                addLog(`Toggling rule ${ruleId} to ${enabled ? 'enabled' : 'disabled'}...`, 'info');
            }
            
            function loadMoreActivity() {
                if (!ws || ws.readyState !== WebSocket.OPEN) {
                    addLog('Not connected to dashboard server', 'error');
                    return;
                }
                
                activityLimit += 10;
                ws.send(JSON.stringify({
                    type: 'get_activity',
                    limit: activityLimit
                }));
                
                addLog(`Loading more activity (limit: ${activityLimit})...`, 'info');
            }
            
            function refreshActivity() {
                if (!ws || ws.readyState !== WebSocket.OPEN) {
                    addLog('Not connected to dashboard server', 'error');
                    return;
                }
                
                ws.send(JSON.stringify({
                    type: 'get_activity',
                    limit: activityLimit
                }));
                
                addLog('Refreshing activity...', 'info');
            }
            
            function addLog(message, type = 'info') {
                const logOutput = document.getElementById('logOutput');
                const entry = document.createElement('div');
                entry.className = `log-entry ${type}`;
                entry.textContent = `[${new Date().toLocaleTimeString()}] ${message}`;
                logOutput.appendChild(entry);
                logOutput.scrollTop = logOutput.scrollHeight;
            }
            
            function clearLog() {
                document.getElementById('logOutput').innerHTML = '';
            }
            
            // Initialize
            document.addEventListener('DOMContentLoaded', () => {
                connectWebSocket();
                addLog('Dashboard initialized', 'info');
                
                // Request initial data
                setTimeout(() => {
                    if (ws && ws.readyState === WebSocket.OPEN) {
                        ws.send(JSON.stringify({ type: 'get_activity', limit: activityLimit }));
                    }
                }, 1000);
                
                // Auto-refresh metrics every 10 seconds
                setInterval(() => {
                    if (ws && ws.readyState === WebSocket.OPEN) {
                        // Metrics are sent automatically by server
                    }
                }, 10000);
            });
        </script>
    </body>
    </html>
    '''
    
    @app.route('/')
    def index():
        return render_template_string(DASHBOARD_HTML)
    
    print("Starting Automation Dashboard on http://localhost:5002")
    app.run(debug=True, port=5002)

if __name__ == '__main__':
    print("Userland Automation Dashboard")
    print("=" * 50)
    print("1. Dashboard Web Interface: http://localhost:5002")
    print("2. WebSocket Server: ws://localhost:8766")
    print("3. Make sure main chat server is running")
    print("=" * 50)
    
    # Start WebSocket server in background thread
    import asyncio
    from threading import Thread
    
    def run_websocket_server():
        asyncio.set_event_loop(asyncio.new_event_loop())
        start_server = run_dashboard_server()
        asyncio.get_event_loop().run_until_complete(start_server)
        asyncio.get_event_loop().run_forever()
    
    ws_thread = Thread(target=run_websocket_server, daemon=True)
    ws_thread.start()
    
    # Start web interface
    run_dashboard_web()
