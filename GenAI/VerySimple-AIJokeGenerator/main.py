from openai import OpenAI
import os

class JokeGenerator:
    def __init__(self):
        # Ensure OPENAI_API_KEY is set in environment variables
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    def generate(self, topic="programming"):
        response = self.client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": f"Tell me a short joke about {topic}."}]
        )
        return response.choices[0].message.content

def main():
    gen = JokeGenerator()
    print(gen.generate("Python loops"))

if __name__ == "__main__":
    main()
