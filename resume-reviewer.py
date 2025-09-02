from openai import OpenAI
client = OpenAI()

response = client.responses.create(
  prompt={
    "id": "pmpt_68a6eaecfe188195afe6a59d1d30e73e0f2c4403e69de02e",
    "version": "3"
  }
)