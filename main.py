
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI
from google import genai




# Load environment variables from .env file
env_file = Path(__file__).parent / '.env'
print(f"Loading environment variables from: {env_file}")
if env_file.exists():
    load_dotenv(dotenv_path=env_file) 
else:
    print(f"Warning: .env file not found at {env_file}. Environment variables may not be loaded.")

client_openai = OpenAI()
client_genai = genai.Client()
model = "gpt-5-mini"

def openai_client(client):
    print("Hello from ai-workspace!")
    user_input = input("Enter your name: ")
    data = f"Hello, I'm {user_input}! How are you?"
    print(data)
    print("Processing your input...")
    response = client.responses.create(model=model, input=data)
    print("Response from OpenAI:")
    print(response.output_text)

def genai_client(client):
    print("Hello from ai-workspace!")
    user_input = input("Enter your name: ")
    data = f"Hello, I'm {user_input}! How are you?"
    print(data)
    print("Processing your input...")
    response = client.models.generate_content(model="gemini-2.5-flash", contents=data)
    print("Response from Google GenAI:")
    print(response.text)

def main():
    openai_client(client_openai)
    genai_client(client_genai)


if __name__ == "__main__":
    main()
