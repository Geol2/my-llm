from utils.Normalization import Normalization

class SimpleTokenizerV1:
    def __init__(self, vocab):
        self.str_to_int = vocab
        self.int_to_str = {i: s for s, i in vocab.items()}

    def encode(self, vocab):
        ids = [self.str_to_int[s] for s in vocab]
        return ids

    def decode(self, ids):
        text = " ".join([self.int_to_str[i] for i in ids])
        text = Normalization.clean_text(text)

        return text

    