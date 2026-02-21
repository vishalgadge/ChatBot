from mcp.server.fastmcp import FastMCP
import urllib.request
import json
import base64
import os

# Initialize the MCP Server
# This creates a server named "GitHub Tool"
mcp = FastMCP("GitHub Tool")

# We get the token from environment variables (standard for servers)
GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN")

# The @mcp.tool() decorator tells the server "This function is a tool for the AI"
@mcp.tool()
def get_github_content(owner: str, repo: str, path: str) -> str:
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

if __name__ == "__main__":
    # This starts the server and listens for connections
    mcp.run()