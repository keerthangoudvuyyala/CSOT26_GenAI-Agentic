import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

class ChatAgent:
    def __init__(self,model,N):
        self.model = model
        self.N = N
        self.client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=os.environ["OPENAI_API_KEY"],)
        self.messeges =[{"role": "system", "content": "You are a helpful assistant."}]

    def overflow(self):
            if len(self.messeges) > (2 * self.N) + 1:
                self.messeges = [self.messeges[0]] + self.messeges[3:]
    def call_model(self,prompt: str) :
        self.messeges.append({"role": "user", "content": prompt})
        self.overflow()
        response = self.client.chat.completions.create(
            model=self.model,
            messages=self.messeges,
        )
        reply = response.choices[0].message.content
        self.messeges.append({"role": "assistant", "content": reply})
        return f"[AGENT]: {reply}"

def run_chatbot():
    model =input("which model do you want chose:")
    N = int(input("what do you rolling buffer throtle to be:"))
    agent = ChatAgent(model,N)
    while True:
        agent.overflow()
        user_input = input("\n[USER]:")
        if user_input in['exit','stop']:
            break
        else:
            print(agent.call_model(user_input))



if __name__ == "__main__":


   run_chatbot()



