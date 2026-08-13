import re

class Normalization:
    
    @staticmethod
    def preprocess_text(text) -> list:
        # 특수문자 분리
        preprocess = re.split(r'([,.:;?_!"()\']|--|\s)', text)
        return preprocess

    @staticmethod
    def clean_text(text) -> str:
        # 특수문자 제거
        clean_text = re.sub(r'\s+([,.:;?_!"()\']|--|\s)', r'\1', text)
        return clean_text