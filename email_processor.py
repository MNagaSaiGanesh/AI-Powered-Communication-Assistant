import imaplib
import email
import pandas as pd
import re
from datetime import datetime, timedelta
from typing import List, Dict, Any
from config import Config

class EmailProcessor:
    def __init__(self):
        self.config = Config()
        self.connection = None
        
    def connect_to_email(self):
        """Connect to email server using IMAP"""
        try:
            self.connection = imaplib.IMAP4_SSL(self.config.EMAIL_SERVER, self.config.EMAIL_PORT)
            self.connection.login(self.config.EMAIL_USERNAME, self.config.EMAIL_PASSWORD)
            self.connection.select('INBOX')
            return True
        except Exception as e:
            print(f"Error connecting to email: {e}")
            return False
    
    def fetch_emails_from_csv(self, csv_path: str = "Email Dataset.csv") -> List[Dict[str, Any]]:
        """Fetch emails from CSV file (for demo purposes)"""
        try:
            df = pd.read_csv(csv_path)
            emails = []
            
            for _, row in df.iterrows():
                email_data = {
                    'sender': row['sender'],
                    'subject': row['subject'],
                    'body': row['body'],
                    'date': row['sent_date'],
                    'message_id': f"msg_{len(emails)}"
                }
                emails.append(email_data)
            
            return emails
        except Exception as e:
            print(f"Error reading CSV: {e}")
            return []
    
    def filter_support_emails(self, emails: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Filter emails based on support keywords"""
        filtered_emails = []
        
        for email in emails:
            subject_lower = email['subject'].lower()
            body_lower = email['body'].lower()
            
            # Check if email contains support keywords
            if any(keyword in subject_lower or keyword in body_lower for keyword in self.config.SUPPORT_KEYWORDS):
                filtered_emails.append(email)
        
        return filtered_emails
    
    def extract_contact_info(self, email_body: str) -> Dict[str, str]:
        """Extract contact information from email body"""
        contact_info = {}
        
        # Extract phone numbers
        phone_pattern = r'(\+?1?[-.\s]?)?\(?([0-9]{3})\)?[-.\s]?([0-9]{3})[-.\s]?([0-9]{4})'
        phone_match = re.search(phone_pattern, email_body)
        if phone_match:
            contact_info['phone'] = phone_match.group(0)
        
        # Extract email addresses
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        email_matches = re.findall(email_pattern, email_body)
        if email_matches:
            contact_info['alternate_emails'] = email_matches
        
        return contact_info
    
    def analyze_sentiment(self, text: str) -> str:
        """Simple sentiment analysis based on keyword matching"""
        text_lower = text.lower()
        
        positive_count = sum(1 for word in self.config.POSITIVE_WORDS if word in text_lower)
        negative_count = sum(1 for word in self.config.NEGATIVE_WORDS if word in text_lower)
        
        if negative_count > positive_count:
            return 'Negative'
        elif positive_count > negative_count:
            return 'Positive'
        else:
            return 'Neutral'
    
    def determine_priority(self, email: Dict[str, Any]) -> str:
        """Determine email priority based on keywords and content"""
        subject_lower = email['subject'].lower()
        body_lower = email['body'].lower()
        
        # Check for urgent keywords
        if any(keyword in subject_lower or keyword in body_lower for keyword in self.config.URGENT_KEYWORDS):
            return 'Urgent'
        
        # Check for billing issues (usually urgent)
        if 'billing' in body_lower or 'charge' in body_lower or 'refund' in body_lower:
            return 'Urgent'
        
        # Check for system access issues
        if 'cannot access' in body_lower or 'blocked' in body_lower or 'down' in body_lower:
            return 'Urgent'
        
        return 'Not Urgent'
    
    def process_emails(self, csv_path: str = "Email Dataset.csv") -> List[Dict[str, Any]]:
        """Main method to process emails from CSV"""
        # Fetch emails from CSV
        emails = self.fetch_emails_from_csv(csv_path)
        
        # Filter support emails
        filtered_emails = self.filter_support_emails(emails)
        
        # Process each email
        processed_emails = []
        for email in filtered_emails:
            processed_email = {
                'message_id': email['message_id'],
                'sender': email['sender'],
                'subject': email['subject'],
                'body': email['body'],
                'date': email['date'],
                'sentiment': self.analyze_sentiment(email['body']),
                'priority': self.determine_priority(email),
                'contact_info': self.extract_contact_info(email['body']),
                'processed_at': datetime.now().isoformat()
            }
            processed_emails.append(processed_email)
        
        # Sort by priority (Urgent first)
        processed_emails.sort(key=lambda x: (x['priority'] == 'Urgent', x['date']), reverse=True)
        
        return processed_emails
