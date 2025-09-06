import sqlite3
import json
from datetime import datetime
from typing import List, Dict, Any, Optional

class DatabaseManager:
    def __init__(self, db_path: str = "email_assistant.db"):
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """Initialize the database with required tables"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Create emails table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS emails (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                message_id TEXT UNIQUE,
                sender TEXT,
                subject TEXT,
                body TEXT,
                date TEXT,
                sentiment TEXT,
                priority TEXT,
                contact_info TEXT,
                ai_response TEXT,
                status TEXT DEFAULT 'pending',
                processed_at TEXT,
                response_generated_at TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Create analytics table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS analytics (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT,
                total_emails INTEGER,
                urgent_emails INTEGER,
                positive_sentiment INTEGER,
                negative_sentiment INTEGER,
                neutral_sentiment INTEGER,
                resolved_emails INTEGER,
                pending_emails INTEGER,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def save_emails(self, emails: List[Dict[str, Any]]) -> bool:
        """Save processed emails to database"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            for email in emails:
                cursor.execute('''
                    INSERT OR REPLACE INTO emails 
                    (message_id, sender, subject, body, date, sentiment, priority, 
                     contact_info, ai_response, status, processed_at, response_generated_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ''', (
                    email.get('message_id'),
                    email.get('sender'),
                    email.get('subject'),
                    email.get('body'),
                    email.get('date'),
                    email.get('sentiment'),
                    email.get('priority'),
                    json.dumps(email.get('contact_info', {})),
                    email.get('ai_response', ''),
                    email.get('status', 'pending'),
                    email.get('processed_at'),
                    email.get('response_generated_at')
                ))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error saving emails: {e}")
            return False
    
    def get_emails(self, status: Optional[str] = None, priority: Optional[str] = None) -> List[Dict[str, Any]]:
        """Retrieve emails from database with optional filters"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            query = "SELECT * FROM emails"
            params = []
            
            if status or priority:
                conditions = []
                if status:
                    conditions.append("status = ?")
                    params.append(status)
                if priority:
                    conditions.append("priority = ?")
                    params.append(priority)
                
                query += " WHERE " + " AND ".join(conditions)
            
            query += " ORDER BY priority DESC, date DESC"
            
            cursor.execute(query, params)
            rows = cursor.fetchall()
            
            emails = []
            for row in rows:
                email = {
                    'id': row[0],
                    'message_id': row[1],
                    'sender': row[2],
                    'subject': row[3],
                    'body': row[4],
                    'date': row[5],
                    'sentiment': row[6],
                    'priority': row[7],
                    'contact_info': json.loads(row[8]) if row[8] else {},
                    'ai_response': row[9],
                    'status': row[10],
                    'processed_at': row[11],
                    'response_generated_at': row[12],
                    'created_at': row[13]
                }
                emails.append(email)
            
            conn.close()
            return emails
        except Exception as e:
            print(f"Error retrieving emails: {e}")
            return []
    
    def update_email_status(self, message_id: str, status: str) -> bool:
        """Update email status"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                UPDATE emails SET status = ? WHERE message_id = ?
            ''', (status, message_id))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error updating email status: {e}")
            return False
    
    def get_analytics(self, days: int = 7) -> Dict[str, Any]:
        """Get analytics data for the specified number of days"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Get total emails in last N days
            cursor.execute('''
                SELECT COUNT(*) FROM emails 
                WHERE date(created_at) >= date('now', '-{} days')
            '''.format(days))
            total_emails = cursor.fetchone()[0]
            
            # Get urgent emails
            cursor.execute('''
                SELECT COUNT(*) FROM emails 
                WHERE priority = 'Urgent' AND date(created_at) >= date('now', '-{} days')
            '''.format(days))
            urgent_emails = cursor.fetchone()[0]
            
            # Get sentiment breakdown
            cursor.execute('''
                SELECT sentiment, COUNT(*) FROM emails 
                WHERE date(created_at) >= date('now', '-{} days')
                GROUP BY sentiment
            '''.format(days))
            sentiment_data = dict(cursor.fetchall())
            
            # Get status breakdown
            cursor.execute('''
                SELECT status, COUNT(*) FROM emails 
                WHERE date(created_at) >= date('now', '-{} days')
                GROUP BY status
            '''.format(days))
            status_data = dict(cursor.fetchall())
            
            # Get emails from last 24 hours
            cursor.execute('''
                SELECT COUNT(*) FROM emails 
                WHERE date(created_at) >= date('now', '-1 day')
            ''')
            emails_24h = cursor.fetchone()[0]
            
            conn.close()
            
            return {
                'total_emails': total_emails,
                'urgent_emails': urgent_emails,
                'emails_24h': emails_24h,
                'sentiment_breakdown': sentiment_data,
                'status_breakdown': status_data,
                'resolved_emails': status_data.get('resolved', 0),
                'pending_emails': status_data.get('pending', 0)
            }
        except Exception as e:
            print(f"Error getting analytics: {e}")
            return {}
    
    def save_analytics(self, analytics_data: Dict[str, Any]) -> bool:
        """Save analytics data"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO analytics 
                (date, total_emails, urgent_emails, positive_sentiment, negative_sentiment, 
                 neutral_sentiment, resolved_emails, pending_emails)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                datetime.now().strftime('%Y-%m-%d'),
                analytics_data.get('total_emails', 0),
                analytics_data.get('urgent_emails', 0),
                analytics_data.get('sentiment_breakdown', {}).get('Positive', 0),
                analytics_data.get('sentiment_breakdown', {}).get('Negative', 0),
                analytics_data.get('sentiment_breakdown', {}).get('Neutral', 0),
                analytics_data.get('resolved_emails', 0),
                analytics_data.get('pending_emails', 0)
            ))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error saving analytics: {e}")
            return False
