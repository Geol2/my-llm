import re

text = "Hello, world. is This~ a test?"

result = re.split(r'([,.:;?_!"()\']|~|\s)', text)
result = [item for item in result if item.strip()]

print(result)

with open('00_the-verdict.txt', 'r', encoding='utf-8') as f:
    raw_text = f.read()
    preprocessed = re.split(r'([,.:;?_!"()\']|~|\s)', raw_text)
    preprocessed = [item for item in preprocessed if item.strip()]

    print(preprocessed[:30])