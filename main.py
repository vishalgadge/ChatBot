import streamlit as st
import google.generativeai as genai
import urllib.request
import json
import base64

# Step 4: Configure the Google LLM
# Replace 'YOUR_API_KEY' with your actual key from https://aistudio.google.com/app/apikey
try:
    GOOGLE_API_KEY = st.secrets["GOOGLE_API_KEY"]
except (FileNotFoundError, KeyError):
    st.error("Secrets not found! Please run 'python setup_secrets.py' to create the credentials folder.")
    st.stop()
genai.configure(api_key=GOOGLE_API_KEY)

# Optional: Add GitHub Token to increase rate limits and access private repos
# Replace 'YOUR_GITHUB_TOKEN' with the token you generated
# Optional: Get GitHub Token from secrets if available
GITHUB_TOKEN = st.secrets.get("GITHUB_TOKEN", None)

# Define a "Tool" for the Agent
# This function allows the AI to fetch code from GitHub
def get_github_content(owner: str, repo: str, path: str):
    """Fetches file content or directory listing from a public GitHub repository."""
    url = f"https://api.github.com/repos/{owner}/{repo}/contents/{path}"
    try:
        req = urllib.request.Request(url)
        if GITHUB_TOKEN:
            req.add_header("Authorization", f"Bearer {GITHUB_TOKEN}")
            
        with urllib.request.urlopen(req) as response:
            data = json.loads(response.read().decode())
            
            # If it's a file, decode the content
            if isinstance(data, dict) and 'content' in data:
                return base64.b64decode(data['content']).decode('utf-8')
            
            # If it's a directory, list files
            if isinstance(data, list):
                return "Directory listing: " + ", ".join([f['name'] for f in data])
                
            return "Unknown response format"
    except Exception as e:
        return f"GitHub API Error: {str(e)}"

model = genai.GenerativeModel('gemini-flash-latest', tools=[get_github_content])

# Step 1 & 2: Set up the UI and Title
st.title("Noob AI")

# Initialize chat history
# This acts as the "memory" for the chatbot. 
# Without this, the chat would clear every time you type a new message.
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages from history on app rerun
# This loop draws the previous conversation on the screen.
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Step 3: User Input
# st.chat_input creates the text box at the bottom of the screen.
if prompt := st.chat_input("What is on your mind?"):
    
    # Display user message in chat message container immediately
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Add user message to chat history so it stays on screen
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Send data to LLM and display response
    with st.chat_message("assistant"):
        # 1. Convert Streamlit history to Gemini history format
        gemini_history = []
        for message in st.session_state.messages[:-1]: # Exclude the latest user message we just added
            role = "user" if message["role"] == "user" else "model"
            gemini_history.append({"role": role, "parts": [message["content"]]})

        # 2. Start a chat session with history and send the new prompt
        chat_session = model.start_chat(
            history=gemini_history,
            enable_automatic_function_calling=True
        )
        response = chat_session.send_message(prompt)
        st.markdown(response.text)
    
    st.session_state.messages.append({"role": "assistant", "content": response.text})
