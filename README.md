# my-llm

『밑바닥부터 만들면서 배우는 LLM』 2장 — 텍스트 데이터 다루기 실습 저장소.

원시 텍스트를 토큰으로 쪼개고, 어휘(vocabulary)를 만들고, 토크나이저를 직접 구현하며 BPE까지 따라갑니다.

## 참고 도서

- **『밑바닥부터 만들면서 배우는 LLM』** — 세바스찬 라시카(Sebastian Raschka) 지음, 박해선 옮김, 길벗, 2025
- 원서: ***Build a Large Language Model (From Scratch)*** — Manning, 2024
- 원서 코드: [rasbt/LLMs-from-scratch](https://github.com/rasbt/LLMs-from-scratch)
- 번역서 코드: [rickiepark/llm-from-scratch](https://github.com/rickiepark/llm-from-scratch)

실습 원문 `00_the-verdict.txt`는 이디스 워튼(Edith Wharton)의 단편 *The Verdict*(1908)로, 저작권이 만료된 퍼블릭 도메인 텍스트입니다. 번역서 저장소에서 내려받습니다.

BPE 관련 논문 PDF는 [`docs/`](docs/)에 정리해두었습니다.

## 요구 사항

- Python 3.10 이상 (개발 환경: 3.14)

```bash
pip install -r requirements.txt
```

가상환경을 쓰는 편이 안전합니다.

```bash
python -m venv .venv
```

```bash
.venv\Scripts\Activate.ps1
```

## 실행 방법

**반드시 프로젝트 루트에서 실행하세요.** 스크립트를 직접 실행하면 파이썬이 *그 파일이 있는 폴더*를 모듈 검색 경로에 넣기 때문에, `v1/Tokenizer.py`를 직접 돌리면 `utils`/`v2`를 찾지 못해 `ModuleNotFoundError`가 납니다.

```bash
python 06_useSimpleTokenizerV2.py
```

`v1/`, `v2/` 안의 파일을 단독으로 테스트하려면 모듈 형식으로 실행합니다.

```bash
python -m v2.Tokenizer
```

## 학습 순서

번호 순서대로 실행하면 됩니다. 각 단계가 이전 단계 위에 쌓입니다.

| 파일 | 내용 |
|---|---|
| `00_theVerdict.py` | 실습용 원문(이디스 워튼, *The Verdict*)을 내려받습니다 |
| `01_printWordByBook.py` | 파일을 읽고 글자 수와 앞부분을 출력합니다 |
| `02_splitArrayByBook.py` | 정규식으로 텍스트를 토큰 단위로 분리합니다 |
| `03_BookTokenDict.py` | 토큰 → ID 딕셔너리(어휘)를 만듭니다 |
| `04_useSimpleTokenizerV1.py` | V1 토크나이저로 인코딩/디코딩 |
| `05_useSimpleTokenizerV1-1.py` | 어휘 내용과 마지막 항목들을 확인합니다 |
| `06_useSimpleTokenizerV2.py` | V2 — 모르는 단어를 `<\|unk\|>`로 처리 |
| `07.bytePairEncoding.py` | tiktoken(GPT-2의 BPE) 사용 |

## 폴더 구조

```
my-llm/
├── 00_the-verdict.txt      실습 원문
├── 00~07_*.py              장별 실행 스크립트
├── v1/                     1차 구현 — 모르는 단어는 KeyError
│   ├── Normalization.py    정규식 토큰 분리 / 복원
│   ├── Tokenizer.py        파일 읽기, 어휘 생성
│   └── SimpleTokenizerV1.py
├── v2/                     2차 구현 — 특수 토큰 지원
│   ├── Normalization.py
│   ├── Tokenizer.py
│   └── SimpleTokenizer.py
├── docs/                   BPE 관련 논문 PDF (docs/README.md 참고)
└── requirements.txt
```

`v1`과 `v2`는 같은 구조를 유지한 채 나란히 둡니다. 덮어쓰지 않고 버전을 남겨야 무엇이 달라졌는지 비교할 수 있기 때문입니다.

## 핵심 개념

### 토큰 분리

```python
re.split(r'([,.:;?_!"()\']|--|\s)', text)
```

패턴을 괄호로 감싸면 **구분자도 결과에 포함**됩니다. 구두점을 버리지 않고 독립 토큰으로 남기기 위한 것입니다. `--`가 빠지면 `Jack--one` 같은 덩어리가 하나의 토큰이 되어 어휘가 불필요하게 커집니다.

분리 결과에는 공백과 빈 문자열이 섞이므로 걸러냅니다.

```python
[item.strip() for item in preprocessed if item.strip()]
```

### 어휘 생성

```python
all_words = sorted(set(preprocessed))
all_words.extend(["<|endoftext|>", "<|unk|>"])
vocab = {token: integer for integer, token in enumerate(all_words)}
```

- `set` — 중복 제거
- `sorted` — 순서 고정. 생략하면 실행할 때마다 같은 단어에 다른 ID가 배정됩니다(파이썬이 문자열 해시에 매번 다른 시드를 쓰기 때문)
- `extend`는 `sorted` **다음에** — 특수 토큰이 정렬에 휩쓸리지 않고 항상 마지막 두 ID를 갖습니다

`00_the-verdict.txt` 기준 결과는 **1132** (고유 토큰 1130 + 특수 토큰 2)입니다.

### 특수 토큰

| 토큰 | 역할 |
|---|---|
| `<\|unk\|>` | 어휘에 없는 단어 |
| `<\|endoftext\|>` | 서로 무관한 문서 사이의 경계 |

`<|endoftext|>`를 텍스트에 삽입할 때는 **양옆에 공백**을 두어야 합니다. `<`, `>`, `|`는 분리 대상이 아니라서 붙여 쓰면 뒷단어와 한 덩어리가 됩니다.

```python
text = " <|endoftext|> ".join((text1, text2))
```

### V1과 V2의 차이

`encode`에서 모르는 단어를 치환하는 한 줄이 전부입니다.

```python
preprocessed = [t if t in self.str_to_int else "<|unk|>" for t in preprocessed]
```

V2는 처음 보는 단어에도 죽지 않지만, 대신 **디코딩해도 원문이 복원되지 않습니다.** 어휘에 없는 단어의 정보가 인코딩 시점에 이미 사라지기 때문입니다. 이 손실이 07장에서 BPE로 넘어가는 이유입니다. BPE는 단어를 더 작은 조각으로 쪼개기 때문에 어휘에 없는 단어도 표현할 수 있습니다. 자세한 배경은 [`docs/README.md`](docs/README.md)를 참고하세요.
