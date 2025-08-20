"""
Step-by-step process for the assignment (Hugging Face Spaces version):
1. Set up environment and install dependencies (see requirements.txt).
2. This app uses Gradio for the frontend, BeautifulSoup for scraping, and requests for API calls.
3. The frontend allows user to input website URL and chat with the bot.
4. All logic is in this file for clarity.
"""
import gradio as gr
import requests
from bs4 import BeautifulSoup

# Your Perplexity API key from Artil subscription
API_KEY = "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"  # Replace with your actual API key

# Scrape website content
def scrape_website(url):
    try:
        resp = requests.get(url, timeout=10)
        soup = BeautifulSoup(resp.text, 'html.parser')
        text = ' '.join([t for t in soup.stripped_strings])
        return text[:3000]
    except Exception as e:
        return f"Failed to fetch: {e}"

# Chatbot function
def chat_with_website(user_message, website_content):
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
    return reply

# Gradio interface
def chatbot_interface(url, user_message, history):
    website_content = scrape_website(url)
    reply = chat_with_website(user_message, website_content)
    history = history or []
    history.append((user_message, reply))
    return history, history

with gr.Blocks() as demo:
    gr.Markdown("# Website Chatbot (Perplexity + Web Scrape)")
    url_input = gr.Textbox(label="Website URL", value="https://botpenguin.com/")
    chatbot = gr.Chatbot()
    user_input = gr.Textbox(label="Your question:")
    state = gr.State([])
    btn = gr.Button("Ask")
    btn.click(fn=chatbot_interface, inputs=[url_input, user_input, state], outputs=[chatbot, state])

demo.launch()
