from v1.Tokenizer import Tokenizer

tokenizer = Tokenizer()
tokenizer.file_path = "00_the-verdict.txt"

raw_text = tokenizer.open()
tokenizer.raw_text = raw_text
print(raw_text)

builded_vocab = tokenizer.build_vocab()

print(builded_vocab.items())

for i, item in enumerate(list(builded_vocab.items())[-5:]):
    print(item)