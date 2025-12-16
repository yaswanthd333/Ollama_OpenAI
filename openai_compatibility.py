from openai import OpenAI

client = OpenAI(
    base_url='http://localhost:11434/v1/',
    api_key='ollama',  # required but ignored
)

responses_result = client.responses.create(
  model='mistral:7b-instruct-v0.2-q4_K_M',
  input='Explain AI engineering to me',
)
print(responses_result.output_text)