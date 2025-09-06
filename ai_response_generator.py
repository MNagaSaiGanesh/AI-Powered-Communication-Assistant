import openai
import json
from datetime import datetime
from typing import Dict, Any, List
from config import Config

class AIResponseGenerator:
    def __init__(self):
        self.config = Config()
        openai.api_key = self.config.OPENAI_API_KEY
        
        # Knowledge base for common support queries
        self.knowledge_base = {
            "login_issues": {
                "common_causes": [
                    "Incorrect password",
                    "Account not verified",
                    "Two-factor authentication issues",
                    "Browser cache problems"
                ],
                "solutions": [
                    "Reset password using the 'Forgot Password' link",
                    "Check spam folder for verification email",
                    "Clear browser cache and cookies",
                    "Try incognito/private browsing mode"
                ]
            },
            "billing_issues": {
                "common_causes": [
                    "Duplicate charges",
                    "Payment method declined",
                    "Subscription renewal problems",
                    "Refund processing delays"
                ],
                "solutions": [
                    "Check payment method validity",
                    "Contact billing department for refunds",
                    "Verify subscription status",
                    "Review billing history in account settings"
                ]
            },
            "api_integration": {
                "common_causes": [
                    "Invalid API key",
                    "Rate limiting",
                    "Authentication issues",
                    "Documentation confusion"
                ],
                "solutions": [
                    "Verify API key in developer settings",
                    "Check rate limits and quotas",
                    "Review API documentation",
                    "Test with sample requests"
                ]
            },
            "system_access": {
                "common_causes": [
                    "Server maintenance",
                    "Network connectivity issues",
                    "Account suspension",
                    "Security restrictions"
                ],
                "solutions": [
                    "Check system status page",
                    "Verify network connection",
                    "Contact support for account review",
                    "Wait for maintenance completion"
                ]
            }
        }
    
    def identify_query_type(self, email_body: str) -> str:
        """Identify the type of support query"""
        body_lower = email_body.lower()
        
        if any(keyword in body_lower for keyword in ['login', 'password', 'access', 'verify', 'verification']):
            return 'login_issues'
        elif any(keyword in body_lower for keyword in ['billing', 'charge', 'payment', 'refund', 'pricing']):
            return 'billing_issues'
        elif any(keyword in body_lower for keyword in ['api', 'integration', 'crm', 'third-party']):
            return 'api_integration'
        elif any(keyword in body_lower for keyword in ['down', 'server', 'system', 'blocked', 'inaccessible']):
            return 'system_access'
        else:
            return 'general'
    
    def generate_contextual_response(self, email: Dict[str, Any]) -> str:
        """Generate contextual response using RAG and prompt engineering"""
        query_type = self.identify_query_type(email['body'])
        sentiment = email['sentiment']
        priority = email['priority']
        
        # Get relevant knowledge base information
        kb_info = self.knowledge_base.get(query_type, {})
        
        # For demo purposes, use fallback response
        # In production, uncomment the OpenAI API call below
        return self._generate_fallback_response(email, query_type, sentiment)
        
        # Uncomment for OpenAI API usage:
        # try:
        #     # Use OpenAI API for response generation
        #     response = openai.ChatCompletion.create(
        #         model="gpt-3.5-turbo",
        #         messages=[
        #             {"role": "system", "content": "You are a professional customer support representative. Generate helpful, empathetic, and solution-oriented responses."},
        #             {"role": "user", "content": prompt}
        #         ],
        #         max_tokens=500,
        #         temperature=0.7
        #     )
        #     
        #     return response.choices[0].message.content.strip()
        # 
        # except Exception as e:
        #     print(f"Error generating AI response: {e}")
        #     return self._generate_fallback_response(email, query_type, sentiment)
    
    def _create_prompt(self, email: Dict[str, Any], query_type: str, kb_info: Dict, sentiment: str, priority: str) -> str:
        """Create a detailed prompt for the AI model"""
        prompt = f"""
        Customer Email Details:
        - Sender: {email['sender']}
        - Subject: {email['subject']}
        - Body: {email['body']}
        - Sentiment: {sentiment}
        - Priority: {priority}
        - Query Type: {query_type}
        
        Knowledge Base Information:
        {json.dumps(kb_info, indent=2)}
        
        Instructions:
        1. Generate a professional and empathetic response
        2. Acknowledge the customer's sentiment appropriately
        3. Provide specific solutions based on the query type
        4. Include relevant details from the knowledge base
        5. Maintain a helpful and solution-oriented tone
        6. If urgent, emphasize immediate action steps
        7. Keep the response concise but comprehensive
        
        Generate the response:
        """
        return prompt
    
    def _generate_fallback_response(self, email: Dict[str, Any], query_type: str, sentiment: str) -> str:
        """Generate a fallback response when AI API is not available"""
        base_response = f"Thank you for contacting us regarding: {email['subject']}\n\n"
        
        if sentiment == 'Negative':
            base_response += "I understand your frustration, and I apologize for any inconvenience caused. "
        elif sentiment == 'Positive':
            base_response += "Thank you for your positive feedback! "
        
        if query_type == 'login_issues':
            base_response += "For login issues, please try resetting your password or checking your email for verification links. If the problem persists, our technical team will investigate further."
        elif query_type == 'billing_issues':
            base_response += "For billing concerns, please check your payment method and review your account settings. Our billing team will review your case and provide updates."
        elif query_type == 'api_integration':
            base_response += "For API integration questions, please verify your API key and check our documentation. Our developer support team can assist with specific implementation details."
        elif query_type == 'system_access':
            base_response += "For system access issues, please check our status page for any ongoing maintenance. If the issue persists, our technical team will investigate immediately."
        else:
            base_response += "We have received your request and will review it carefully. Our support team will provide a detailed response shortly."
        
        base_response += "\n\nBest regards,\nSupport Team"
        
        return base_response
    
    def generate_batch_responses(self, emails: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Generate responses for a batch of emails"""
        responses = []
        
        for email in emails:
            response = self.generate_contextual_response(email)
            email_with_response = email.copy()
            email_with_response['ai_response'] = response
            email_with_response['response_generated_at'] = datetime.now().isoformat()
            responses.append(email_with_response)
        
        return responses
