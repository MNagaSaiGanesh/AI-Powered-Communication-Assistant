# AI-Powered Communication Assistant

An intelligent email management system that automatically processes support emails, analyzes sentiment, prioritizes urgent requests, and generates contextual responses using AI.

## Features

### Core Functionality
- **Email Retrieval & Filtering**: Automatically fetches and filters support-related emails
- **Sentiment Analysis**: Categorizes emails as Positive, Negative, or Neutral
- **Priority Detection**: Identifies urgent emails based on keywords and content
- **AI Response Generation**: Uses RAG (Retrieval-Augmented Generation) to create contextual responses
- **Information Extraction**: Extracts contact details and key information from emails
- **Analytics Dashboard**: Comprehensive analytics and visualization

### Technical Features
- **Priority Queue**: Urgent emails are processed first
- **Context-Aware Responses**: AI responses consider customer sentiment and query type
- **Knowledge Base Integration**: RAG system with domain-specific knowledge
- **Real-time Analytics**: Live dashboard with charts and statistics
- **Email Status Management**: Track resolved/pending emails

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd AI-Powered-Communication-Assistant
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   - Copy `env_example.txt` to `.env`
   - Fill in your email credentials and OpenAI API key

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Access the dashboard**
   - Open your browser and go to `http://localhost:5000`

## Configuration

### Email Setup
- **Gmail**: Use App Password for authentication
- **Outlook**: Use OAuth2 or App Password
- **IMAP**: Configure server settings in `config.py`

### OpenAI Setup
- Get API key from OpenAI
- Add to `.env` file
- Ensure sufficient credits for API usage

## Usage

### Processing Emails
1. Click "Process Emails" button on the dashboard
2. System will:
   - Read emails from CSV (demo mode) or IMAP
   - Filter support-related emails
   - Analyze sentiment and priority
   - Generate AI responses
   - Save to database

### Dashboard Features
- **Analytics**: View total emails, urgent count, resolved/pending status
- **Charts**: Sentiment analysis and status breakdown
- **Email List**: Browse and filter processed emails
- **Email Details**: View full email content and AI response
- **Response Editing**: Modify AI-generated responses
- **Status Management**: Mark emails as resolved

### Filtering Options
- **All**: Show all processed emails
- **Urgent**: Show only urgent priority emails
- **Resolved**: Show resolved emails
- **Pending**: Show pending emails

## Architecture

### Components
1. **EmailProcessor**: Handles email retrieval, filtering, and analysis
2. **AIResponseGenerator**: Generates contextual responses using RAG
3. **DatabaseManager**: Manages data persistence and analytics
4. **Flask App**: REST API and web interface
5. **Dashboard**: Interactive web interface

### Data Flow
1. Emails → EmailProcessor → Filtering → Analysis
2. Analyzed Emails → AIResponseGenerator → Contextual Responses
3. Processed Data → DatabaseManager → Storage
4. Dashboard → API → Real-time Display

## API Endpoints

- `GET /api/emails` - Retrieve emails with optional filters
- `POST /api/process-emails` - Process emails from source
- `GET /api/analytics` - Get analytics data
- `PUT /api/email/<id>/status` - Update email status
- `PUT /api/email/<id>/response` - Update AI response

## Customization

### Adding New Query Types
1. Update `knowledge_base` in `ai_response_generator.py`
2. Modify `identify_query_type()` method
3. Add new keywords to `config.py`

### Modifying Priority Rules
1. Update `URGENT_KEYWORDS` in `config.py`
2. Modify `determine_priority()` in `email_processor.py`

### Custom Sentiment Analysis
1. Replace keyword-based analysis with ML models
2. Update `analyze_sentiment()` method
3. Add model training pipeline

## Troubleshooting

### Common Issues
1. **Email Connection Failed**: Check credentials and server settings
2. **OpenAI API Error**: Verify API key and credits
3. **Database Error**: Ensure SQLite permissions
4. **Template Not Found**: Check file paths and structure

### Debug Mode
- Set `debug=True` in `app.py`
- Check console for detailed error messages
- Use browser developer tools for frontend issues

## Future Enhancements

- **Real-time Email Processing**: IMAP integration for live email monitoring
- **Advanced ML Models**: Custom sentiment analysis and classification
- **Email Templates**: Pre-defined response templates
- **Team Collaboration**: Multi-user support and assignment
- **Integration APIs**: Connect with CRM and ticketing systems
- **Mobile App**: Native mobile application
- **Advanced Analytics**: Machine learning insights and predictions

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## Support

For support and questions, please open an issue in the repository or contact the development team.
