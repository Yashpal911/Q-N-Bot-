import streamlit as st

from agent import agent

if "messages" not in st.session_state:
    st.session_state.messages=[]


st.set_page_config(
    page_title="Email Sending Bot | AI Assistant",
    page_icon="🤖",
    layout="centered"
)

st.title("Email Sender Bot")

# st.caption("AI Assistant powered by Google Search and Weather Tools")

query = st.chat_input()


if st.session_state.messages:
    for message in st.session_state.messages:

        if message["role"] == "user":
            st.chat_message("user").markdown(message["content"])

        elif message["role"] == "ai":
            st.chat_message("ai").markdown(message["content"])



if query:
    st.session_state.messages.append({'role':'user', 'content':query})
    st.chat_message('user').markdown(query)
    if query.lower() == 'end':
        st.chat_message('ai').markdown("Thanks for connecting with me! Feel free to start another conversation anytime.")
        st.session_state.messages.append({'role':'ai', 'content':"Thanks for connecting with me! Feel free to start another conversation anytime."})
        st.stop()
    with st.spinner('Thinking ..'):
        try:
            res = agent.invoke({
                "messages": st.session_state.messages
            })
            ai_response = res['messages'][-1].content
            st.chat_message('ai').markdown(ai_response)
            st.session_state.messages.append({'role':'ai','content':ai_response})
        except:
            st.chat_message('ai').markdown("Something Might Wrong, Try again")

