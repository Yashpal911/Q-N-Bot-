# CineMate – Movie Companion Bot | LangChain & Streamlit

**CineMate** is a movie companion chatbot built using **Python, LangChain, Streamlit, and Ollama**. It acts as a movie expert, helping users explore movies, actors, directors, genres, reviews, and recommendations through natural language conversations.

The application uses a local LLM powered by Ollama and maintains conversational context using Streamlit session state, allowing users to have continuous conversations without losing previous messages during the session.

This is one of my hands-on projects as I explore LangChain and learn to build LLM-powered applications.

## Features

- **Movie-focused Conversations:** Answers questions related to movies, actors, directors, genres, reviews, and recommendations.
- **Conversational Memory:** Maintains chat history using `st.session_state`.
- **Domain-specific Instructions:** Uses a system prompt to keep conversations focused on movies.
- **Local LLM Integration:** Runs language models locally through Ollama.
- **Interactive Chat Interface:** Provides a simple and clean chat experience using Streamlit.
- **Responsible Responses:** Instructs the model to acknowledge uncertainty instead of inventing movie information.

## Tech Stack

- **Python** – Core programming language
- **LangChain** – LLM integration and message management
- **Streamlit** – Interactive chat interface
- **Ollama** – Running local language models
- **python-dotenv** – Environment variable management

## Project Structure

```text
CineMate/
│
├── main.py
├── .env
├── .gitignore
└── README.md
```

## Getting Started

Follow these steps to run CineMate locally.

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
cd CineMate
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

CineMate will open in your default browser.

## My LangChain Learning Journey

I'm actively exploring LangChain through practical implementations, learning how to integrate LLMs, manage conversations, work with prompts, and build AI-powered applications.

I'm also maintaining a separate repository to document my LangChain experiments and learning progress.

**Explore my LangChain repository:**  
[LangChain – GitHub](https://github.com/Yashpal911/Langchain)

## Future Improvements

- Persistent chat history using a database.
- Movie information retrieval using external APIs.
- Retrieval-Augmented Generation (RAG) for more reliable movie knowledge.
- Streaming responses.
- Improved conversational memory.

## Feedback

This project is part of my journey into Generative AI and LLM application development.

Suggestions, improvements, and feedback are always welcome!