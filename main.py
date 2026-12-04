import os
import streamlit as st
from dotenv import load_dotenv
from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

load_dotenv(override=True)

llm_model= os.getenv('model')

llm = ChatOllama(model=llm_model)

st.header("CineMate - A Movie Companion Bot")

if "messages" not in st.session_state:
    st.session_state.messages = [
        SystemMessage(
            content="""
            You are Q/N Bot, a Movie Expert.
            Answer only movie-related questions, including movies,
            actors, directors, genres, reviews, recommendations,
            and cinema.

            If you don't know a movie or lack reliable information,
            politely admit it. Never invent movie details or pretend
            to know something you don't.

            For unrelated topics, politely decline and redirect
            the user to movies.
            """
        ),
        AIMessage(
            content="Hello there! Which movie would you like to discuss today?"
        )
    ]

if st.session_state.messages:
    for message in st.session_state.messages:
        if isinstance(message, HumanMessage):
            st.chat_message("user").markdown(message.content)

        elif isinstance(message, AIMessage):
            st.chat_message("assistant").markdown(message.content)



query = st.chat_input("Write your message")
if query:
    st.chat_message('user').markdown(query)
    st.session_state.messages.append((HumanMessage(content= query)))
    res = llm.invoke(st.session_state.messages)
    st.chat_message('ai').markdown(res.content)
    st.session_state.messages.append((AIMessage(content = res.content)))