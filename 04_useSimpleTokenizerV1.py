from v1.SimpleTokenizerV1 import SimpleTokenizerV1
from v1.Tokenizer import Tokenizer

tokenizer = Tokenizer()
tokenizer.file_path = "00_the-verdict.txt"
raw_text = tokenizer.open()
preprocessed = tokenizer.preprocessed()
complete_vocab = tokenizer.build_vocab()

#print("======= raw_text =======")
#print(raw_text)
#print("======= preprocessed =======")
#print(preprocessed)
#print("======= complete_vocab =======")
#print(complete_vocab)

print("======= SimpleTokenizerV1 =======")
#simpleToken = SimpleTokenizerV1(complete_vocab)
#ids = simpleToken.encode(preprocessed)
#text = simpleToken.decode(ids)
#print(text)

tokenizer2 = Tokenizer()
tokenizer2.raw_text = "Hello, do you like tea?"
preprocessed2 = tokenizer2.preprocessed()
print(tokenizer2.raw_text)

build_vocab2 = tokenizer2.build_vocab()
print(build_vocab2)

simpleToken2 = SimpleTokenizerV1(build_vocab2)
ids2 = simpleToken2.encode(preprocessed2)
text2 = simpleToken2.decode(ids2)

print(ids2)
print(text2)