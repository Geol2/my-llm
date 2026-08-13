# docs — BPE 관련 논문

07장(Byte Pair Encoding)의 배경이 되는 논문 모음입니다. 읽는 순서는 아래 목록 순서를 권합니다.

## 1. Neural Machine Translation of Rare Words with Subword Units (2016)

Rico Sennrich, Barry Haddow, Alexandra Birch · [arXiv:1508.07909](https://arxiv.org/abs/1508.07909)

`2016_Sennrich_BPE_Neural-Machine-Translation-of-Rare-Words-with-Subword-Units.pdf`

**BPE를 NLP에 처음 도입한 논문.** 원래 BPE는 1994년 Philip Gage가 만든 데이터 압축 알고리즘인데(자주 나오는 바이트 쌍을 새 심볼로 치환), 이를 단어 분할에 전용했습니다. 우리가 06장에서 겪은 문제 — 어휘에 없는 단어(OOV)를 `<|unk|>`로 뭉개면 정보가 사라진다 — 를 "단어를 더 작은 조각으로 쪼개면 된다"로 해결합니다. 이 저장소에서 딱 한 편만 읽는다면 이것입니다.

## 2. Language Models are Unsupervised Multitask Learners (2019, GPT-2)

Alec Radford et al. · [OpenAI](https://openai.com/research/better-language-models)

`2019_Radford_GPT-2_Language-Models-are-Unsupervised-Multitask-Learners.pdf`

`tiktoken`이 실제로 쓰는 **바이트 수준(byte-level) BPE**를 설명합니다. 유니코드 문자가 아니라 바이트를 기본 단위로 삼기 때문에, 기본 어휘 256개만으로 세상의 모든 문자열을 표현할 수 있고 `<|unk|>`가 아예 필요 없어집니다. 2.2절 Input Representation 부분이 핵심입니다.

## 3. Subword Regularization (2018)

Taku Kudo · [arXiv:1804.10959](https://arxiv.org/abs/1804.10959)

`2018_Kudo_Subword-Regularization.pdf`

BPE의 대안인 **유니그램 언어 모델** 분할. 같은 단어를 여러 방식으로 쪼갤 수 있다는 점을 오히려 데이터 증강에 활용합니다.

## 4. SentencePiece (2018)

Taku Kudo, John Richardson · [arXiv:1808.06226](https://arxiv.org/abs/1808.06226)

`2018_Kudo-Richardson_SentencePiece.pdf`

공백으로 단어를 나눌 수 없는 언어(한국어·일본어·중국어)를 위해, **공백조차 하나의 문자로 취급**하는 방식. 한글 처리에 관심 있다면 읽어볼 만합니다.

## 5. Byte Pair Encoding is Suboptimal for Language Model Pretraining (2020)

Kaj Bostrom, Greg Durrett · [arXiv:2004.03720](https://arxiv.org/abs/2004.03720)

`2020_Bostrom-Durrett_BPE-is-Suboptimal-for-LM-Pretraining.pdf`

BPE가 만능이 아니라는 반론. 유니그램 분할이 형태소 경계와 더 잘 맞고 downstream 성능도 낫다는 실험 결과입니다. 마지막에 읽으면 균형이 잡힙니다.

---

## PDF가 없는 원전

- **Philip Gage (1994), "A New Algorithm for Data Compression"**, *The C/C++ Users Journal* 12(2)
  BPE의 원조 논문이지만 상용 잡지 기고문이라 무료 PDF가 없습니다. 알고리즘 자체는 1번 논문 3.2절에 요약되어 있습니다.
