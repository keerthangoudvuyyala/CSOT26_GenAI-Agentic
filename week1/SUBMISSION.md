what i learned,built and decided is as follows:
1) I first learned about api usage and Hygiene from oline documents like using .env file and why. 
2) I learned that modern generative AI models are completely stateless. They retain zero memory of preceding turns or user interactions once an individual request finishes processing.
3) I then learned how to use open ai sdk and how to create an api key 
4) I lerned that by using a list "conversation_history" i can an Illusion that the chatbot remembers the previous conversations
5) learnt oops basics and implemented them
6) in the chatbot.py i 1) I first started by making the `ChatAgent` class to hold my setup, taking `model` and `N` (for my rolling buffer limit), and making my `self.messeges` list start with a system prompt.
7) I then used the `python-dotenv` package to load my secret key safely into my setup using `os.environ["OPENAI_API_KEY"]` without hardcoding it.
8) I learned how to create a `while True:` loop in my terminal that asks the user what model and buffer limit they want right at the start using `input()`, and then keeps waiting for my input until I type `exit` or `stop`.
9) I made a `call_model` function that packs my message into the history, checks for `overflow()`, fires the list to the API, and then appends the bot's reply so the conversation keeps growing.
10) I then found it super confusing when the server replied because it sends back a massive chunk of data. It took me a while to realize I had to use `response.choices[0].message.content` just to get the simple text string.
11) I also faced a funny bug where my terminal prints the word `None` after every bot reply. This is because I wrote `print(agent.call_model(user_input))` in my loop, but my `call_model` function doesn't actually have a `return` statement in it! Also, I misspelled `messages` as `self.messeges`, but as long as I kept it the same everywhere, python didn't care and it still worked!