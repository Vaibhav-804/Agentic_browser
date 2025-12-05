import streamlit as st
from langchain_groq import ChatGroq
from langchain_community.tools import ArxivQueryRun, WikipediaQueryRun, DuckDuckGoSearchRun
from langchain_community.utilities import WikipediaAPIWrapper, ArxivAPIWrapper  
from langchain_classic.agents import AgentType, initialize_agent
from langchain_classic.callbacks import StreamlitCallbackHandler
import os
from dotenv import load_dotenv



## Inbuilt tool of wikipedia     

api_wrapper_wiki=WikipediaAPIWrapper(top_k_results=1, doc_content_chars_max=250)
wiki = WikipediaQueryRun(api_wrapper=api_wrapper_wiki)
wiki.name

## ARxiv tool
api_wrapper_arxiv = ArxivAPIWrapper(top_k_results=1, doc_content_chars_max=250)
arx = ArxivQueryRun(api_wrapper=api_wrapper_arxiv)
arx.name

search = DuckDuckGoSearchRun(name="Search")

st.title("Langchain- Chat with Search")
"""
In this example we are using 'streamlitCallbackHandler' to display the thoughts and actions of the agent
"""

#Sidebar
st.sidebar.title("Settings")
api_key=st.sidebar.text_input("Enter your Groq API Key:", type="password")

if "messages" not in st.session_state:
    st.session_state["messages"]=[
        {"role":"assistant","content":"Hi, I am a chatbot who can search the web. How can I help you today?"}
    ]
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg['content'])

if prompt:=st.chat_input(placeholder="What is machine learning?"):
    if not api_key:
        st.warning("Please enter your Groq API key")
        st.stop()
    st.session_state.messages.append({"role":"user", "content": prompt})
    st.chat_message("user").write(prompt)

    llm = ChatGroq(groq_api_key=api_key, model_name="llama-3.3-70b-versatile", streaming=True)
    tools=[search, arx, wiki]

    search_agent=initialize_agent(tools, llm, agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION, handling_parsing_errors=True)

    with st.chat_message("assistant"):
        st_cb=StreamlitCallbackHandler(st.container(), expand_new_thoughts=False)
        response=search_agent.run(st.session_state.messages, callbacks=[st_cb])
        st.session_state.messages.append({'role':'assistant',"content":response})
        st.write(response)