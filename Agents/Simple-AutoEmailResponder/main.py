import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

class EmailAgent:
    def __init__(self, persona="Professional Assistant"):
        self.persona = persona

    def analyze_email(self, email_body):
        """Determines the intent of the email."""
        prompt = f"Analyze the following email and categorize it as 'Inquiry', 'Complaint', or 'Greeting'.\n\nEmail: {email_body}"
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content

    def draft_response(self, email_body, intent):
        """Generates a response based on the intent."""
        prompt = f"You are a {self.persona}. The user received an email with the intent '{intent}'. Write a polite and professional response to this email:\n\n{email_body}"
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content

def main():
    agent = EmailAgent()
    
    # Simulated incoming email
    incoming_email = "Hello, I am interested in your pricing plans for the Enterprise tier. Could you send me a brochure?"
    
    print(f"Incoming Email: {incoming_email}")
    
    intent = agent.analyze_email(incoming_email)
    print(f"Detected Intent: {intent}")
    
    draft = agent.draft_response(incoming_email, intent)
    print(f"\n--- Drafted Response ---\n{draft}")

if __name__ == "__main__":
    main()
