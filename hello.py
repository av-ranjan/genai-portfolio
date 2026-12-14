import anthropic

client = anthropic.Anthropic()  # reads the key from the environment

message = client.messages.create(
    model="claude-sonnet-5-5",  # check the docs if this name has changed
    max_tokens=300,
    messages=[{"role": "user", "content": "Explain what an API is in two sentences."}],
)

print(message.content[0].text)