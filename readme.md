# QN-Bot

QN-Bot is a Python chatbot project with three Streamlit applications:

- **QN Bot with tools** - a general-purpose assistant that uses a local Ollama model, Nimble web search, and WeatherAPI.
- **QN Bot - Movie Companion** - a movie-focused chatbot for films, actors, directors, genres, and recommendations.
- **Email Agent** - an AI email assistant that collects recipient, subject, and message details before sending email through Gmail.

The applications use Streamlit session state to keep conversations visible during the current browser session.

## Features

### Tool-enabled QN Bot

- Conversational responses from a locally hosted Ollama model
- Google-compatible web search through the LangChain Nimble search tool
- Current weather lookup by city through WeatherAPI
- Chat history maintained in Streamlit session state
- Agent instructions for general knowledge, real-time search, weather, and follow-up questions

### Movie Companion

- Dedicated movie-expert system prompt
- Questions and recommendations about films, actors, directors, genres, and cinema
- Polite refusal of unrelated topics
- Conversation history for follow-up questions

### Email Agent

- Collects the sender name, recipient email address, email topic, subject, and message content
- Generates a clear, professional email
- Reviews the complete recipient, subject, and body with the user before sending
- Requires explicit confirmation before invoking the email-sending tool
- Sends email through Gmail using SMTP with SSL
- Reports successful delivery or explains sending errors

## Technology

- Python 3.12
- Streamlit
- LangChain agents
- LangChain Ollama
- LangChain Nimble
- Ollama
- WeatherAPI
- Gmail SMTP
- python-dotenv
- Requests

## Repository Structure

```text
QN-Bot/
├── qn_bot_with_tools/
│   ├── app.py          # Streamlit interface for the tool-enabled bot
│   ├── agents.py       # Ollama model and LangChain agent configuration
│   └── tools.py        # Nimble search and weather tools
├── qn_bot/
│   └── main.py         # Streamlit movie companion application
├── email_agent/
│   ├── app.py          # Streamlit interface for the email agent
│   ├── agent.py        # Ollama model and LangChain email-agent configuration
│   └── tools.py        # Gmail SMTP email-sending tool
├── .env                # Local environment variables (not committed)
├── .gitignore
└── readme.md
```

## Prerequisites

- Python 3.10 or newer
- [Ollama](https://ollama.com/) installed and running
- A Nimble API key for web search
- A WeatherAPI key for weather queries
- A Gmail account and Gmail app password for the Email Agent

The project was developed with Python 3.12.

## Installation

### 1. Clone the repository

```powershell
git clone https://github.com/Yashpal911/QN-Bot.git
cd QN-Bot
```

### 2. Create and activate a virtual environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation scripts, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 4. Install an Ollama model

The default configuration uses `qwen3:1.7b`:

```powershell
ollama pull qwen3:1.7b
ollama serve
```

Keep Ollama running while using any of the applications.

## Configuration

Create a `.env` file in the repository root. It is already ignored by Git.

```env
model=qwen3:1.7b
NIMBLE_API_KEY=your_nimble_api_key
weather_api_key=your_weatherapi_key
app_mail=yourname@gmail.com
app_password=your_gmail_app_password
```

Environment variables:

| Variable | Used by | Description |
| --- | --- | --- |
| `model` | All Ollama applications | Ollama model name |
| `NIMBLE_API_KEY` | Tool-enabled bot | API key for Nimble search |
| `weather_api_key` | Tool-enabled bot | API key from WeatherAPI |
| `app_mail` | Email Agent | Gmail account used as the sender |
| `app_password` | Email Agent | Gmail app password used with SMTP |

Use a separate API key for local development. If a key has already been shared or committed, revoke it and generate a replacement.

## Running the Applications

Run the tool-enabled assistant:

```powershell
cd qn_bot_with_tools
streamlit run app.py
```

Run the movie companion:

```powershell
cd qn_bot
streamlit run main.py
```

Run the Email Agent:

```powershell
cd email_agent
streamlit run app.py
```

Streamlit normally opens the application at `http://localhost:8501`.

## Usage

- Type a message in the chat input.
- In the tool-enabled app, ask questions that need recent information or current weather.
- Use the weather tool by including a city, for example: `What is the weather in Pune?`
- Enter `end` in the tool-enabled app to stop the current interaction.
- Use the movie companion for films and cinema-related questions.
- Start the Email Agent and provide the sender name, recipient email, topic, and any required context.
- Review the complete generated email, then reply explicitly with confirmation such as `send` or `yes`.
- Use `end` in the Streamlit chat to finish a session if needed.

## How It Works

The tool-enabled application initializes a `ChatOllama` model and creates a LangChain agent with two tools:

1. `google_search` searches the web using `NimbleSearchTool`.
2. `weather_tool` requests current weather data from WeatherAPI.

Streamlit stores chat messages in `st.session_state.messages`, rebuilds the on-screen conversation on each rerun, and sends the conversation to the agent for follow-up context.

The movie companion sends the complete session message list to Ollama, including a movie-only system message.

The Email Agent uses `ChatOllama` and a LangChain agent with one `send_email` tool. The agent gathers missing details, generates the draft, and only calls the SMTP tool after the user confirms it.

The Gmail sender tool uses `smtp.gmail.com` over SSL on port 465. Two-factor authentication must be enabled on the Gmail account, and an app password should be used instead of the normal account password.

## What I Learned and Achieved

This project helped me turn LLM concepts into working applications and gain practical experience with:

- Integrating a locally hosted Large Language Model with Ollama
- Building conversational applications using Streamlit
- Managing chat state and conversation history with `st.session_state`
- Designing system prompts for specific assistant personalities and responsibilities
- Configuring LangChain agents with reusable tools
- Calling external APIs for real-time data
- Sending email safely through Gmail SMTP
- Designing confirmation-based agent workflows
- Combining web search with an LLM instead of relying only on model knowledge
- Handling environment variables and API keys securely with `python-dotenv`
- Building both a general-purpose agent and a domain-specific movie assistant
- Structuring multiple Python applications within one repository
- Debugging module imports, package dependencies, local model setup, and API integrations
- Understanding the difference between direct model invocation and agent-based tool execution

Through these projects, I achieved working proofs of concept for a tool-enabled general assistant, a specialized movie companion, and an email assistant. I also learned how to connect language models to practical real-world tasks while keeping configuration and conversation behavior configurable.

## Troubleshooting

### Ollama is not reachable

Confirm that Ollama is running:

```powershell
ollama list
ollama serve
```

If the configured model is missing:

```powershell
ollama pull qwen3:1.7b
```

### Module import errors

Activate the virtual environment and reinstall the dependencies:

```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Run each app from its own directory so its Python modules can be imported correctly.

### API or tool errors

- Confirm that `.env` is in the repository root.
- Check that key names match exactly.
- Verify that the API keys are valid and have available quota.
- Restart Streamlit after changing `.env`.

### Email is not sending

- Confirm that `app_mail` contains the complete Gmail address.
- Confirm that `app_password` is a Gmail app password, not the normal account password.
- Enable two-factor authentication on the Gmail account and generate a new app password if needed.
- Check that SMTP access is allowed for the account and that the recipient address is valid.
- Never place spaces or line breaks inside the app password value in `.env`.

## Security

Never commit real API keys, Gmail credentials, or `.env` files. The repository `.gitignore` excludes `.env`, but secret values should still be managed with care. Rotate credentials immediately if a key is exposed in chat logs, screenshots, source control, or an old repository commit.
