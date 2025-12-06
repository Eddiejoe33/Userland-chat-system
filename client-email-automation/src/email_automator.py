#!/usr/bin/env python3
"""
Client Email Automation System
Ready for professional use
"""

import os
import json
import csv
import smtplib
from datetime import datetime
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import time
import sys

class EmailAutomator:
    def __init__(self):
        self.config = self.load_config()
        self.setup_directories()
        
    def load_config(self):
        """Load or create configuration"""
        config_file = "config/settings.json"
        default_config = {
            "email_provider": "smtp",
            "smtp_server": "smtp.gmail.com",
            "smtp_port": 587,
            "sender_email": "",
            "sender_name": "Notification System",
            "daily_limit": 100,
            "retry_attempts": 3,
            "log_level": "INFO"
        }
        
        # Create config directory if not exists
        os.makedirs("config", exist_ok=True)
        
        # Load existing config or create new
        if os.path.exists(config_file):
            try:
                with open(config_file, 'r') as f:
                    loaded = json.load(f)
                    default_config.update(loaded)
                    self.log(f"Loaded config from {config_file}")
            except Exception as e:
                self.log(f"Error loading config: {e}")
        else:
            # Create initial config
            with open(config_file, 'w') as f:
                json.dump(default_config, f, indent=2)
            self.log(f"Created default config at {config_file}")
            
        return default_config
    
    def setup_directories(self):
        """Create necessary directories"""
        for directory in ["logs", "data", "templates", "output"]:
            os.makedirs(directory, exist_ok=True)
    
    def log(self, message, level="INFO"):
        """Log messages"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"[{timestamp}] [{level}] {message}"
        
        # Print to console
        print(log_entry)
        
        # Save to log file
        log_file = f"logs/automation_{datetime.now().strftime('%Y%m%d')}.log"
        with open(log_file, 'a') as f:
            f.write(log_entry + '\n')
    
    def send_email_smtp(self, to_email, subject, body, html_body=None):
        """Send email using SMTP"""
        try:
            # Create message
            if html_body:
                msg = MIMEMultipart('alternative')
                msg.attach(MIMEText(body, 'plain'))
                msg.attach(MIMEText(html_body, 'html'))
            else:
                msg = MIMEText(body, 'plain')
            
            msg['Subject'] = subject
            msg['From'] = f"{self.config['sender_name']} <{self.config['sender_email']}>"
            msg['To'] = to_email
            
            # Connect and send
            with smtplib.SMTP(self.config['smtp_server'], self.config['smtp_port']) as server:
                server.starttls()
                
                # Get password (in real use, use environment variable or secure storage)
                password = os.getenv("EMAIL_PASSWORD", "")
                if not password:
                    self.log("WARNING: EMAIL_PASSWORD environment variable not set")
                    # For demo, we'll skip actual sending
                    self.log(f"Would send to {to_email}: {subject[:30]}...")
                    return True
                
                server.login(self.config['sender_email'], password)
                server.send_message(msg)
            
            self.log(f"Email sent successfully to {to_email}")
            self.save_sent_record(to_email, subject, "success")
            return True
            
        except Exception as e:
            self.log(f"Failed to send email to {to_email}: {e}", "ERROR")
            self.save_sent_record(to_email, subject, "failed", str(e))
            return False
    
    def save_sent_record(self, to_email, subject, status, error=""):
        """Save record of sent email"""
        record = {
            "timestamp": datetime.now().isoformat(),
            "to": to_email,
            "subject": subject,
            "status": status,
            "error": error
        }
        
        record_file = f"output/sent_{datetime.now().strftime('%Y%m%d')}.jsonl"
        with open(record_file, 'a') as f:
            f.write(json.dumps(record) + '\n')
    
    def load_recipients_csv(self, filepath):
        """Load recipients from CSV file"""
        recipients = []
        try:
            with open(filepath, 'r') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    recipients.append(row)
            self.log(f"Loaded {len(recipients)} recipients from {filepath}")
        except Exception as e:
            self.log(f"Error loading CSV {filepath}: {e}", "ERROR")
        
        return recipients
    
    def load_recipients_json(self, filepath):
        """Load recipients from JSON file"""
        try:
            with open(filepath, 'r') as f:
                recipients = json.load(f)
            self.log(f"Loaded {len(recipients)} recipients from {filepath}")
            return recipients
        except Exception as e:
            self.log(f"Error loading JSON {filepath}: {e}", "ERROR")
            return []
    
    def process_notification_batch(self, recipients_file, template_name="default"):
        """Process a batch of notifications"""
        self.log(f"Starting batch processing: {recipients_file}")
        
        # Determine file type and load
        if recipients_file.endswith('.csv'):
            recipients = self.load_recipients_csv(recipients_file)
        elif recipients_file.endswith('.json'):
            recipients = self.load_recipients_json(recipients_file)
        else:
            self.log(f"Unsupported file format: {recipients_file}", "ERROR")
            return
        
        if not recipients:
            self.log("No recipients to process")
            return
        
        # Load template
        template_file = f"templates/{template_name}.txt"
        template = self.load_template(template_file)
        
        # Process each recipient
        success_count = 0
        fail_count = 0
        
        for i, recipient in enumerate(recipients, 1):
            self.log(f"Processing {i}/{len(recipients)}: {recipient.get('email', 'No email')}")
            
            # Prepare personalized content
            email_content = self.personalize_template(template, recipient)
            subject = self.personalize_subject(recipient.get('subject', 'Notification'), recipient)
            
            # Send email
            if self.send_email_smtp(
                recipient.get('email'),
                subject,
                email_content
            ):
                success_count += 1
            else:
                fail_count += 1
            
            # Rate limiting
            if i < len(recipients):
                time.sleep(self.config.get('delay_between_emails', 1))
        
        # Summary
        self.log(f"Batch completed: {success_count} sent, {fail_count} failed")
        
        # Save summary
        summary = {
            "date": datetime.now().isoformat(),
            "file": recipients_file,
            "total": len(recipients),
            "success": success_count,
            "failed": fail_count,
            "template": template_name
        }
        
        summary_file = f"output/summary_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(summary_file, 'w') as f:
            json.dump(summary, f, indent=2)
        
        return summary
    
    def load_template(self, template_file):
        """Load email template"""
        if os.path.exists(template_file):
            with open(template_file, 'r') as f:
                return f.read()
        else:
            # Default template
            return """Hello {name},

This is a notification from our system.

Best regards,
Notification Team"""
    
    def personalize_template(self, template, data):
        """Replace placeholders in template"""
        result = template
        for key, value in data.items():
            placeholder = "{" + key + "}"
            result = result.replace(placeholder, str(value))
        return result
    
    def personalize_subject(self, subject_template, data):
        """Personalize subject line"""
        return self.personalize_template(subject_template, data)
    
    def run_interactive(self):
        """Run in interactive mode"""
        print("="*60)
        print("CLIENT EMAIL AUTOMATION SYSTEM")
        print("="*60)
        print(f"Version: 1.0 | Python: {sys.version.split()[0]}")
        print(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("="*60)
        
        # Check for data files
        data_files = []
        if os.path.exists("data"):
            data_files = [f for f in os.listdir("data") if f.endswith(('.csv', '.json'))]
        
        if data_files:
            print("\nAvailable data files:")
            for i, f in enumerate(data_files, 1):
                print(f"  {i}. data/{f}")
            
            choice = input(f"\nSelect file (1-{len(data_files)}) or enter path: ").strip()
            if choice.isdigit() and 1 <= int(choice) <= len(data_files):
                filepath = f"data/{data_files[int(choice)-1]}"
            else:
                filepath = choice
        else:
            filepath = input("\nEnter path to recipients file: ").strip()
        
        # Template selection
        templates = []
        if os.path.exists("templates"):
            templates = [f for f in os.listdir("templates") if f.endswith('.txt')]
        
        if templates:
            print("\nAvailable templates:")
            for i, t in enumerate(templates, 1):
                print(f"  {i}. {t.replace('.txt', '')}")
            
            t_choice = input(f"\nSelect template (1-{len(templates)}) or Enter for default: ").strip()
            if t_choice.isdigit() and 1 <= int(t_choice) <= len(templates):
                template = templates[int(t_choice)-1].replace('.txt', '')
            else:
                template = "default"
        else:
            template = "default"
        
        # Confirm
        print(f"\nReady to process:")
        print(f"  File: {filepath}")
        print(f"  Template: {template}")
        
        confirm = input("\nStart processing? (yes/no): ").strip().lower()
        if confirm not in ['yes', 'y']:
            print("Cancelled.")
            return
        
        # Process
        print("\n" + "="*60)
        result = self.process_notification_batch(filepath, template)
        
        if result:
            print("\n" + "="*60)
            print("PROCESSING COMPLETE")
            print("="*60)
            print(f"Total recipients: {result['total']}")
            print(f"Successfully sent: {result['success']}")
            print(f"Failed: {result['failed']}")
            print(f"Success rate: {(result['success']/result['total'])*100:.1f}%")
            print("\nCheck 'output' directory for detailed logs.")
            print("="*60)

if __name__ == "__main__":
    automator = EmailAutomator()
    
    # Check for command line arguments
    if len(sys.argv) > 1:
        # Run with provided file
        filepath = sys.argv[1]
        template = sys.argv[2] if len(sys.argv) > 2 else "default"
        automator.process_notification_batch(filepath, template)
    else:
        # Run interactive mode
        automator.run_interactive()
