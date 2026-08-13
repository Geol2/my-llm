from v2.Normalization import Normalization

class Tokenizer:
    def __init__(self, raw_text=None, vocab=None, size=0):
        self.file_path = ""
        self.raw_text = raw_text if raw_text is not None else ""
        self.vocab = vocab if vocab is not None else {}
        self.size = size

    def open(self):
        # 지정된 파일 경로를 통해 텍스트를 읽을 수 있음
        if self.file_path == "":
            print("파일 경로를 넣으세요.")
            return
        
        with open(self.file_path, "r", encoding="utf-8") as f:
            self.raw_text = f.read()
            return self.raw_text
        
    def preprocessed(self):
        if self.raw_text == "":
            print("raw_text가 비어 있습니다.")
            return 
        
        # 정규식으로 토큰화
        preprocessed = Normalization.preprocess_text(self.raw_text)
        preprocessed = [item for item in preprocessed if item.strip()]

        return preprocessed

    def build_vocab(self):
        all_words = sorted(set(self.preprocessed()))
        all_words.extend(["<|endoftext|>", "<|unk|>"])

        # 딕셔너리 생성 및 속성 저장
        vocab = {token : integer for integer, token in enumerate(all_words)}
        self.vocab = vocab
        self.size = len(self.vocab)

        return vocab



    @staticmethod
    def preprocess_text_v2(text) -> list:
        # 특수문자 분리
        preprocess = re.split(r'([,.:;?_!"()\']|--|\s)', text)
        return preprocess

    @staticmethod
    def clean_text_v2(text) -> str:
        # 특수문자 제거
        clean_text = re.sub(r'\s+([,.:;?_!"()\']|--|\s)', r'\1', text)
        return clean_text