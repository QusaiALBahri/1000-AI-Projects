import os
from openai import OpenAI

# Initialize client (Ensure OPENAI_API_KEY is set in environment variables)
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_story_continuation(current_story):
    """
    Sends the current story to the AI and asks for the next paragraph.
    """
    prompt = f"You are a creative co-writer. Continue the following story with one engaging paragraph. Keep the tone consistent:\n\n{current_story}"
    
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7
    )
    
    return response.choices[0].message.content

def main():
    print("Welcome to StoryCoWriter! (Type 'quit' to stop)")
    story = input("Start your story: ")
    
    while True:
        print("\n--- AI is thinking... ---")
        continuation = generate_story_continuation(story)
        print(f"\nAI: {continuation}")
        
        story += "\n" + continuation
        
        user_input = input("\nAdd to the story or press Enter to let AI continue (or type 'quit'): ")
        if user_input.lower() == 'quit':
            break
        if user_input:
            story += "\n" + user_input

if __name__ == "__main__":
    main()
