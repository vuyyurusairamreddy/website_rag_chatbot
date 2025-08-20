"""
Step-by-step process for the assignment (Streamlit version):
1. Set up environment and install dependencies (see requirements.txt).
2. Store your Perplexity API key in a .env file (see .env.example).
3. This app uses Streamlit for the frontend, BeautifulSoup for scraping, and requests/OpenAI for API calls.
4. Loads the API key from environment variables.
5. The frontend allows user to input website URL and chat with the bot.
6. All logic is in this file for clarity.
"""
import os
os.environ["STREAMLIT_SERVER_FILEWATCHERTYPE"] = "none"

import streamlit as st
from dotenv import load_dotenv
import requests
from bs4 import BeautifulSoup

# Load environment variables
load_dotenv()
API_KEY = os.getenv("PERPLEXITY_API_KEY")

st.set_page_config(page_title="Website Chatbot (ChatGPT + Web Scrape)")
st.title("Website Chatbot (ChatGPT + Web Scrape)")

# Website input
url = st.text_input("Enter website URL", value="https://botpenguin.com/")
if 'website_content' not in st.session_state:
    st.session_state['website_content'] = ''

if st.button("Fetch Website"):
    try:
        resp = requests.get(url, timeout=10)
        soup = BeautifulSoup(resp.text, 'html.parser')
        text = ' '.join([t for t in soup.stripped_strings])
        st.session_state['website_content'] = text[:3000]
        st.success("Website loaded!")
    except Exception as e:
        st.session_state['website_content'] = ''
        st.error(f"Failed to fetch: {e}")

# Chat interface
st.subheader("Chat about the website")
if 'messages' not in st.session_state:
    st.session_state['messages'] = []

user_message = st.text_input("Your question:")
if st.button("Ask") and user_message:
    # Prepare prompt
    website_content = st.session_state['website_content']
    prompt = f"You are a helpful assistant. Use the following website content to answer the user's question.\n\nWebsite Content:\n{website_content}\n\nUser: {user_message}\nAssistant:"
    headers = {
        'Authorization': f'Bearer {API_KEY}',
        'Content-Type': 'application/json'
    }
    data = {
        'model': 'sonar-pro',
        'messages': [
            {'role': 'system', 'content': 'You are a helpful assistant for website Q&A.'},
            {'role': 'user', 'content': prompt}
        ]
    }
    try:
        openai_url = 'https://api.perplexity.ai/chat/completions'
        r = requests.post(openai_url, headers=headers, json=data, timeout=20)
        r.raise_for_status()
        try:
            reply = r.json().get('choices', [{}])[0].get('message', {}).get('content', 'Sorry, no response.')
        except Exception as json_err:
            reply = f"API did not return JSON. Raw response: {r.text}"
    except Exception as e:
        reply = f'Error: {e}'
    st.session_state['messages'].append((user_message, reply))

# Display chat history
for user_msg, bot_msg in st.session_state['messages']:
    st.markdown(f"**You:** {user_msg}")
    st.markdown(f"**Bot:** {bot_msg}")
