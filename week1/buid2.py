import os
from dotenv import load_dotenv
import openai
load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")
if not openai.api_key:
    raise ValueError("API Key not found in your .env file.")
client = openai.OpenAI( base_url="https://openrouter.ai/api/v1")
conversation_history =[ {"role": "system", "content": "You are a helpful assistant."}]
while True:
    user_input = input("\nMaster:")
    if user_input =="/reset":
        conversation_history = [{"role": "system", "content": "You are a helpful assistant."}]
        print('history deleted')
        pass
    elif user_input == "/tokens":
        print("tokens = ",response.usage)
        pass
    elif user_input.lower() in ["leave","stop"] :
        print("servent_bot has left .")
        break
    else:
        conversation_history.append({"role": "user", "content": user_input})
        try:
            response = client.chat.completions.create(
                model="openrouter/free",
                messages=conversation_history,
                temperature=1.2
            )
            reply = response.choices[0].message.content
            print(f"servent_bot reply: {reply}")
            conversation_history.append({"role": "assistant", "content": reply})
        except Exception as e:
            print(f"\n[ERROR] Connection failed: {e}")
            conversation_history.pop()


