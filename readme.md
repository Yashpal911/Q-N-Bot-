# Qn Bot – AI Question & Answer Chatbot | LangChain & Streamlit

**Qn Bot** is an AI-powered question-and-answer chatbot built using **Python, LangChain, Streamlit, and Ollama**.

The application allows users to ask questions and receive conversational responses from a locally running Large Language Model (LLM). Its system prompt can be customized to define the chatbot's personality, behavior, knowledge domain, and response style.

The application maintains conversational context using Streamlit session state, allowing users to have continuous conversations while preserving previous messages during the session.

This project is part of my hands-on journey into **Generative AI and LangChain**, where I'm exploring LLM integration, prompt engineering, conversational memory, and AI-powered application development.

## Features

- **Question & Answer:** Answers user questions through natural language conversations.
- **Customizable System Prompt:** Allows the chatbot's behavior, role, and domain to be customized through system instructions.
- **Conversational Memory:** Maintains chat history using `st.session_state`.
- **Context-aware Responses:** Uses previous conversation messages to provide relevant follow-up answers.
- **Local LLM Integration:** Runs language models locally through Ollama without requiring paid LLM APIs.
- **Interactive Chat Interface:** Provides a simple and user-friendly chat experience using Streamlit.
- **Responsible Responses:** Encourages the model to acknowledge uncertainty instead of generating misleading information.

## Tech Stack

- **Python** – Core programming language
- **LangChain** – LLM integration and message management
- **Streamlit** – Interactive chatbot interface
- **Ollama** – Running local language models
- **langchain-core** – Message handling and conversational structures
- **python-dotenv** – Environment variable management

## Project Structure

```text
Qn-Bot/
│
├── main.py
├── .env
├── .gitignore
└── README.md
```

## Getting Started

Follow these steps to run Qn Bot locally.

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
cd Qn-Bot
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install streamlit python-dotenv langchain-ollama langchain-core
```

### 5. Configure Environment Variables

Create a `.env` file in the project root directory:

```env
model=qwen3:1.7b
```

You can replace `qwen3:1.7b` with any compatible Ollama chat model installed on your system.

### 6. Install and Run Ollama

Make sure [Ollama](https://ollama.com/) is installed and running.

Download your preferred model:

```bash
ollama pull qwen3:1.7b
```

### 7. Run the Application

```bash
streamlit run main.py
```

Qn Bot will open in your default browser.

## My LangChain Learning Journey

I'm actively exploring LangChain through practical implementations, learning how to integrate LLMs, manage conversations, work with system prompts, and build AI-powered applications.

Qn Bot is one of my hands-on projects where I explored local LLM integration, conversational memory, and customizable chatbot behavior.

I'm also maintaining a separate repository to document my LangChain experiments and learning progress.

**Explore my LangChain repository:**

[LangChain – GitHub](https://github.com/Yashpal911/Langchain)

## Future Improvements

- Persistent chat history using a database.
- Streaming responses for a better user experience.
- Improved conversational memory and context management.
- Support for multiple LLM models.
- Customizable chatbot roles and personalities.
- Retrieval-Augmented Generation (RAG) for knowledge-based question answering.

## Feedback

Qn Bot is a learning project developed as part of my journey into **Generative AI, LangChain, and LLM application development**.

Suggestions, improvements, and feedback are always welcome!