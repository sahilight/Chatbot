# Terminal AI Chatbot (Groq)

A small terminal chatbot that sends messages to a Groq-hosted LLM and keeps conversation history so the AI remembers earlier turns.

## Setup

1. Install Python 3.8+
2. `pip install -r requirements.txt`
3. Get a free API key from https://console.groq.com
4. Copy `.env.example` to `.env` and paste your key in

## Run

```
python chat_ai.py
```

Type `exit`, `quit`, or `bye` to stop.

## How it works

1. Loads the API key from `.env`
2. Reads your input in a loop
3. Appends it to a `history` list and sends the whole list to the model
4. Prints the reply and appends it to `history`

## Settings to experiment with (top of `chat_ai.py`)

- `TEMPERATURE`: low = predictable, high = creative
- `MAX_TOKENS`: maximum reply length
- `SYSTEM_PROMPT`: sets the AI's behavior
- `MODEL`: which Groq model to use

## Limitations

- History lives only in memory and is lost when the script closes
- No streaming; replies appear all at once
- Long chats will eventually exceed the model's context limit

## Possible improvements

- Save history to a file
- Stream responses
- Add a web interface
