import os

# Streamlit looks for secrets in a .streamlit folder relative to the app
secrets_dir = ".streamlit"
secrets_file = os.path.join(secrets_dir, "secrets.toml")

# Create the directory
if not os.path.exists(secrets_dir):
    os.makedirs(secrets_dir)
    print(f"Created directory: {secrets_dir}")

# Create the secrets.toml file with placeholders
secrets_template = 'GOOGLE_API_KEY = "YOUR_GOOGLE_API_KEY_HERE"\nGITHUB_TOKEN = "YOUR_GITHUB_TOKEN_HERE"\n'

if not os.path.exists(secrets_file):
    with open(secrets_file, "w") as f:
        f.write(secrets_template)
    print(f"Created file: {secrets_file}")
    print("Action Required: Open .streamlit/secrets.toml and paste your actual keys.")
else:
    print(f"File already exists: {secrets_file}")