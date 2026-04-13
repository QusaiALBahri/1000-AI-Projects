import os
from langchain_openai import ChatOpenAI
from langchain.schema import SystemMessage, HumanMessage

# Set your API Key
os.environ["OPENAI_API_KEY"] = "your-api-key-here"

class PersonalizedTutor:
    def __init__(self, subject):
        self.subject = subject
        self.llm = ChatOpenAI(model="gpt-4", temperature=0.7)
        
        self.system_prompt = (
            f"You are a world-class tutor specializing in {self.subject}. "
            "Your goal is to guide the student step-by-step. "
            "Do NOT give the full answer immediately. Instead, ask probing questions, "
            "provide hints, and verify the student's understanding before moving to the next concept."
        )

    def chat(self, user_input):
        messages = [
            SystemMessage(content=self.system_prompt),
            HumanMessage(content=user_input)
        ]
        
        response = self.llm.invoke(messages)
        return response.content

if __name__ == "__main__":
    print("Welcome to the AI Personalized Tutor!")
    subject = input("What subject do you want to learn today? ")
    tutor = PersonalizedTutor(subject)
    
    print(f"\nTutor: I'm ready to help you master {subject}! What's on your mind?")
    
    while True:
        user_msg = input("You: ")
        if user_msg.lower() in ["exit", "quit", "bye"]:
            break
        
        response = tutor.chat(user_msg)
        print(f"\nTutor: {response}\n")
