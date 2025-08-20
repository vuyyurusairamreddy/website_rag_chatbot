# Website Chatbot (Streamlit + Perplexity API)

## Features
- Scrapes a website URL and lets you chat about its content using Perplexity API
- Interactive web interface built with Streamlit
- Simple one-file implementation (`streamlit_app.py`)
- Secure API key management using environment variables

## Prerequisites
- Python 3.8 or higher
- Perplexity API key

## Setup
1. Clone/download this repository and navigate to the project directory:
   ```sh
   git clone <repository-url>
   cd relinns
   ```

2. Create and activate a virtual environment (recommended):
   ```sh
   python -m venv venv
   source venv/bin/activate  # On Windows: .\venv\Scripts\activate
   ```

3. Install the required dependencies:
   ```sh
   pip install -r requirements.txt
   ```

4. Create a `.env` file in the project root and add your Perplexity API key:
   ```
   PERPLEXITY_API_KEY=your_api_key_here
   ```

## Running the Application
```sh
streamlit run streamlit_app.py
```

This will start the Streamlit development server and automatically open the application in your default web browser. If it doesn't open automatically, you can access it at `http://localhost:8501`.

## How to Use
1. Enter a website URL in the input field (e.g., `https://example.com`)
2. Click "Fetch Website" to load the website content
3. Type your question in the chat input and click "Ask" to get a response based on the website content

## Deployment
For production deployment, you can use Streamlit Cloud, Heroku, or any other platform that supports Python applications. Make sure to set the `PERPLEXITY_API_KEY` as an environment variable in your deployment environment.

## Dependencies
- streamlit: Web application framework
- requests: HTTP requests
- beautifulsoup4: Web scraping
- python-dotenv: Environment variable management
