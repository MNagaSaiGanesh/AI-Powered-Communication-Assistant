#!/usr/bin/env python3
"""
Demo script for the AI-Powered Communication Assistant
Shows the system processing emails and generating responses
"""

from email_processor import EmailProcessor
from ai_response_generator import AIResponseGenerator
from database import DatabaseManager
import json

def main():
    print("🤖 AI-Powered Communication Assistant - Demo")
    print("=" * 60)
    
    # Initialize components
    print("📧 Initializing email processor...")
    processor = EmailProcessor()
    
    print("🧠 Initializing AI response generator...")
    ai_generator = AIResponseGenerator()
    
    print("💾 Initializing database...")
    db_manager = DatabaseManager()
    
    print("\n📨 Processing emails from dataset...")
    # Process emails
    processed_emails = processor.process_emails()
    print(f"✓ Found {len(processed_emails)} support-related emails")
    
    # Show sample of processed emails
    print("\n📊 Sample processed emails:")
    for i, email in enumerate(processed_emails[:3]):
        print(f"\n{i+1}. {email['subject']}")
        print(f"   From: {email['sender']}")
        print(f"   Priority: {email['priority']}")
        print(f"   Sentiment: {email['sentiment']}")
        print(f"   Body: {email['body'][:100]}...")
    
    print("\n🤖 Generating AI responses...")
    # Generate AI responses
    emails_with_responses = ai_generator.generate_batch_responses(processed_emails)
    print(f"✓ Generated responses for {len(emails_with_responses)} emails")
    
    # Show sample responses
    print("\n💬 Sample AI responses:")
    for i, email in enumerate(emails_with_responses[:3]):
        print(f"\n{i+1}. Query: {email['subject']}")
        print(f"   Response: {email['ai_response'][:150]}...")
    
    print("\n💾 Saving to database...")
    # Save to database
    success = db_manager.save_emails(emails_with_responses)
    if success:
        print("✓ Successfully saved all emails to database")
    else:
        print("✗ Failed to save emails to database")
        return
    
    print("\n📈 Analytics Summary:")
    # Get analytics
    analytics = db_manager.get_analytics()
    print(f"   Total emails: {analytics.get('total_emails', 0)}")
    print(f"   Urgent emails: {analytics.get('urgent_emails', 0)}")
    print(f"   Resolved: {analytics.get('resolved_emails', 0)}")
    print(f"   Pending: {analytics.get('pending_emails', 0)}")
    
    sentiment_breakdown = analytics.get('sentiment_breakdown', {})
    print(f"   Sentiment - Positive: {sentiment_breakdown.get('Positive', 0)}, "
          f"Negative: {sentiment_breakdown.get('Negative', 0)}, "
          f"Neutral: {sentiment_breakdown.get('Neutral', 0)}")
    
    print("\n🎯 Priority Queue (Urgent emails first):")
    urgent_emails = [e for e in emails_with_responses if e['priority'] == 'Urgent']
    for i, email in enumerate(urgent_emails[:5]):
        print(f"   {i+1}. {email['subject']} - {email['sender']}")
    
    print("\n✨ Demo completed successfully!")
    print("\n🚀 To start the web dashboard:")
    print("   1. Run: python app.py")
    print("   2. Open: http://localhost:5000")
    print("   3. Click 'Process Emails' to see the full interface")

if __name__ == "__main__":
    main()
