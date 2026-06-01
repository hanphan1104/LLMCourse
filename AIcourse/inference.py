import os
from dotenv import load_dotenv
load_dotenv()
from openai import OpenAI

client= OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
response = client.responses.create(
    model="gpt-5-nano",
    input="Việt Nam hiện nay có bao nhiêu tỉnh thành?"
)

print(response.output_text)