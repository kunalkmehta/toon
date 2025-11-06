import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from toon import encode
import json

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
with open ('user_json.json', 'r') as f:
    data = json.load(f)
data_string = json.dumps(data)
# --- Main Chat Function ---
CUSTOM_PROMPT = f"""
    You are a people analyst, and will answer my questions on the
      basis of only the user data that I am going to provide. 
      Do not get any infomration from anywhere except the user data
       that is provided to you. user data: 
    ${data_string}
    """
#print("Prompt is: ", CUSTOM_PROMPT)
def run_simple_chatbot():
    """
    Initializes the Gemini client and runs a simple, multi-turn chat loop.
    """
    # 1. Check for API Key
    if not api_key:
        print("Error: GEMINI_API_KEY not found in environment variables.")
        return None
    # The client automatically looks for the GEMINI_API_KEY environment variable.
    

    try:
        # 2. Initialize the client
        client = genai.Client(api_key=api_key)
        config = types.GenerateContentConfig(
            system_instruction=CUSTOM_PROMPT
        )
        # 3. Create a chat session with a model that supports multi-turn conversations
        # The 'chat' object automatically manages the history.
        chat = client.chats.create(model="gemini-2.5-flash", config=config) 

        print("Gemini Chatbot Initialized. Type 'quit' or 'exit' to end the chat.")
        print("-" * 50)

        # 4. Start the interactive loop
        while True:
            user_input = input("You: ")
            
            if user_input.lower() in ["quit", "exit"]:
                print("Chat session ended. Goodbye!")
                break

            # 5. Send the message and get the response
            print("Bot: Thinking...")
            response = chat.send_message(user_input)
            
            # 6. Print the response text
            print(f"Bot: {response.text}")
            print("Token count used: ", response.usage_metadata.total_token_count)

    except Exception as e:
        print(f"An error occurred: {e}")

# --- Execution ---
if __name__ == "__main__":
    run_simple_chatbot()