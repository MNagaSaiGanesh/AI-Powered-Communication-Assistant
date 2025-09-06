from flask import Flask, render_template, jsonify, request
from flask_cors import CORS
import json
from datetime import datetime
from email_processor import EmailProcessor
from ai_response_generator import AIResponseGenerator
from database import DatabaseManager

app = Flask(__name__)
CORS(app)

# Initialize components
email_processor = EmailProcessor()
ai_generator = AIResponseGenerator()
db_manager = DatabaseManager()

@app.route('/')
def dashboard():
    """Main dashboard page"""
    return render_template('dashboard.html')

@app.route('/api/emails', methods=['GET'])
def get_emails():
    """Get all processed emails"""
    try:
        status = request.args.get('status')
        priority = request.args.get('priority')
        
        emails = db_manager.get_emails(status=status, priority=priority)
        return jsonify({'success': True, 'emails': emails})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/process-emails', methods=['POST'])
def process_emails():
    """Process emails from CSV and generate responses"""
    try:
        # Process emails
        processed_emails = email_processor.process_emails()
        
        # Generate AI responses
        emails_with_responses = ai_generator.generate_batch_responses(processed_emails)
        
        # Save to database
        success = db_manager.save_emails(emails_with_responses)
        
        if success:
            return jsonify({
                'success': True, 
                'message': f'Processed {len(emails_with_responses)} emails successfully',
                'count': len(emails_with_responses)
            })
        else:
            return jsonify({'success': False, 'error': 'Failed to save emails to database'})
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/analytics', methods=['GET'])
def get_analytics():
    """Get analytics data"""
    try:
        days = request.args.get('days', 7, type=int)
        analytics = db_manager.get_analytics(days)
        return jsonify({'success': True, 'analytics': analytics})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/email/<message_id>/status', methods=['PUT'])
def update_email_status(message_id):
    """Update email status"""
    try:
        data = request.get_json()
        status = data.get('status')
        
        if not status:
            return jsonify({'success': False, 'error': 'Status is required'})
        
        success = db_manager.update_email_status(message_id, status)
        
        if success:
            return jsonify({'success': True, 'message': 'Status updated successfully'})
        else:
            return jsonify({'success': False, 'error': 'Failed to update status'})
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/email/<message_id>/response', methods=['PUT'])
def update_email_response(message_id):
    """Update AI-generated response"""
    try:
        data = request.get_json()
        response = data.get('response')
        
        if not response:
            return jsonify({'success': False, 'error': 'Response is required'})
        
        # Update response in database
        conn = db_manager.conn if hasattr(db_manager, 'conn') else None
        if not conn:
            import sqlite3
            conn = sqlite3.connect(db_manager.db_path)
        
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE emails SET ai_response = ? WHERE message_id = ?
        ''', (response, message_id))
        
        conn.commit()
        conn.close()
        
        return jsonify({'success': True, 'message': 'Response updated successfully'})
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
