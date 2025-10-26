import os 
from dotenv import load_dotenv

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

import sys

prompt_txt = sys.argv[1:]

if len(prompt_txt) == 0:
    print("Error: Prompt empty!")
    sys.exit(0)


from google import genai 

client = genai.Client(api_key=api_key)

response = client.models.generate_content(
    model= 'gemini-2.0-flash-001',
    contents= prompt_txt
)

prompt_tokens = response.usage_metadata.prompt_token_count
response_tokens = response.usage_metadata.candidates_token_count

print(response.text)
print(f'Prompt tokens: {prompt_tokens}')
print(f'Response tokens: {response_tokens}')
