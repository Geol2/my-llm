from v2.Tokenizer import Tokenizer
from v2.SimpleTokenizer import SimpleTokenizer

text1 = "Hello, do you like tea?"
text2 = "In the sunlit terraces of the palace."
text = " <|endoftext|> ".join((text1, text2))

tokenizer = Tokenizer()
tokenizer.file_path = "00_the-verdict.txt"
tokenizer.open()

# 간단한 토크나이저에 넣을 단어 빌드
builded_vocab = tokenizer.build_vocab()

simpleTokenizer = SimpleTokenizer(builded_vocab)
print(simpleTokenizer.encode(text))
print(simpleTokenizer.decode(simpleTokenizer.encode(text)))