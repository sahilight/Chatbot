import os
from dotenv import load_dotenv
from groq import Groq

# 1. Load the API key from the .env file (keeps secrets out of the code)
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise SystemExit("No GROQ_API_KEY found. Create a .env file (see .env.example).")

client = Groq(api_key=api_key)

# 2. Settings you can change and experiment with
MODEL = "llama-3.3-70b-versatile"  # check console.groq.com for current model names
TEMPERATURE = 0.7                  # low = focused, high = creative
MAX_TOKENS = 300                   # cap on reply length
SYSTEM_PROMPT = "You are a helpful assistant."  # sets the AI's behavior

# 3. Conversation history. Models have no memory, so we re-send this every turn.
history = [{"role": "system", "content": SYSTEM_PROMPT}]

print("Chat started. Type exit, quit, or bye to leave.")

# 4. The chat loop
while True:
    user_input = input("You: ").strip()
    if not user_input:
        continue
    if user_input.lower() in ["exit", "quit", "bye"]:
        print("Goodbye!")
        break

    history.append({"role": "user", "content": user_input})

    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=history,
            temperature=TEMPERATURE,
            max_tokens=MAX_TOKENS,
        )
    except Exception as e:
        print("Error calling the API:", e)
        history.pop()  # remove the message that failed
        continue

    reply = response.choices[0].message.content
    history.append({"role": "assistant", "content": reply})
    print("AI:", reply)
