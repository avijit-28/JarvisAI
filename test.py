import openai

# Set up your OpenAI API key
openai.api_key = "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"

# Your code using completion
response = openai.Completion.create(
    engine="davinci",  # or any other engine
    prompt="Translate the following English text to French: '{}'",
    max_tokens=60
)

print(response.choices[0].text.strip())