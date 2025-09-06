#!/usr/bin/env python3
"""
Test script for the AI-Powered Communication Assistant
"""

import sys
import os
from email_processor import EmailProcessor
from ai_response_generator import AIResponseGenerator
from database import DatabaseManager

def test_email_processing():
    """Test email processing functionality"""
    print("Testing Email Processing...")
    
    try:
        processor = EmailProcessor()
        emails = processor.process_emails()
        
        print(f"✓ Successfully processed {len(emails)} emails")
        
        # Check if emails have required fields
        if emails:
            sample_email = emails[0]
            required_fields = ['sender', 'subject', 'body', 'sentiment', 'priority']
            
            for field in required_fields:
                if field not in sample_email:
                    print(f"✗ Missing field: {field}")
                    return False
                else:
                    print(f"✓ Field '{field}' present: {sample_email[field]}")
        
        return True
        
    except Exception as e:
        print(f"✗ Error in email processing: {e}")
        return False

def test_database():
    """Test database functionality"""
    print("\nTesting Database...")
    
    try:
        db = DatabaseManager()
        
        # Test saving emails
        test_emails = [{
            'message_id': 'test_1',
            'sender': 'test@example.com',
            'subject': 'Test Email',
            'body': 'This is a test email',
            'date': '2025-01-01',
            'sentiment': 'Neutral',
            'priority': 'Not Urgent',
            'contact_info': {},
            'ai_response': 'Test response',
            'status': 'pending',
            'processed_at': '2025-01-01T00:00:00',
            'response_generated_at': '2025-01-01T00:00:00'
        }]
        
        success = db.save_emails(test_emails)
        if success:
            print("✓ Successfully saved test email to database")
        else:
            print("✗ Failed to save test email")
            return False
        
        # Test retrieving emails
        emails = db.get_emails()
        if emails:
            print(f"✓ Successfully retrieved {len(emails)} emails from database")
        else:
            print("✗ Failed to retrieve emails from database")
            return False
        
        # Test analytics
        analytics = db.get_analytics()
        if analytics:
            print("✓ Successfully retrieved analytics data")
        else:
            print("✗ Failed to retrieve analytics data")
            return False
        
        return True
        
    except Exception as e:
        print(f"✗ Error in database operations: {e}")
        return False

def test_ai_response():
    """Test AI response generation (without API key)"""
    print("\nTesting AI Response Generation...")
    
    try:
        generator = AIResponseGenerator()
        
        # Test with a sample email
        test_email = {
            'sender': 'test@example.com',
            'subject': 'Help with login issue',
            'body': 'I cannot log into my account. Please help.',
            'sentiment': 'Negative',
            'priority': 'Urgent'
        }
        
        # This will use fallback response since no API key
        response = generator.generate_contextual_response(test_email)
        
        if response and len(response) > 10:
            print("✓ Successfully generated AI response")
            print(f"  Sample response: {response[:100]}...")
        else:
            print("✗ Failed to generate AI response")
            return False
        
        return True
        
    except Exception as e:
        print(f"✗ Error in AI response generation: {e}")
        return False

def main():
    """Run all tests"""
    print("AI-Powered Communication Assistant - System Test")
    print("=" * 50)
    
    tests = [
        test_email_processing,
        test_database,
        test_ai_response
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
        print()
    
    print("=" * 50)
    print(f"Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("✓ All tests passed! System is ready to use.")
        print("\nTo start the application:")
        print("1. Set up your .env file with email credentials and OpenAI API key")
        print("2. Run: python app.py")
        print("3. Open: http://localhost:5000")
    else:
        print("✗ Some tests failed. Please check the errors above.")
        sys.exit(1)

if __name__ == "__main__":
    main()
