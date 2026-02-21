# Noob AI ChatBot

This is a Streamlit-based AI chatbot powered by Google's Gemini model. It includes capabilities to interact with GitHub repositories to fetch file contents and directory listings.

## Features

- **Conversational Interface**: Built with Streamlit for an easy-to-use chat interface.
- **Gemini Integration**: Uses Google's `gemini-flash-latest` model.
- **GitHub Tool**: Allows the AI to fetch code and file structures from public GitHub repositories.
- **MCP Server**: Includes a Model Context Protocol (MCP) server implementation (`github_server.py`).

## Prerequisites

- Python 3.8+
- A Google AI Studio API Key
- (Optional) A GitHub Personal Access Token

## Installation

1. **Navigate to the project folder**.

2. **Install dependencies**:
   ```bash
   pip install streamlit google-generativeai mcp
   ```

3. **Set up Secrets**:
   Run the setup script to create the configuration file for your API keys.
   ```bash
   python setup_secrets.py
   ```
   This will create a `.streamlit/secrets.toml` file. Open this file and paste your `GOOGLE_API_KEY` and `GITHUB_TOKEN`.

## Usage

### Running the ChatBot
To start the main chat application:
```bash
streamlit run main.py
```

### Running the MCP Server
To run the GitHub MCP server:
```bash
python github_server.py
```
