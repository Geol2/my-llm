import torch
from v1.CreateDataLoaderV1 import create_dataloader_v1
from v2.Tokenizer import Tokenizer

#input_ids = torch.tensor([2, 3, 5, 1]) # 각각 토큰 ID가 2, 3, 5, 1이라고 보면 된다

#################################################
############### 테스트 작은 어휘사전 ###############

#vocab_size = 6 # 작은 어휘사전
#output_dim = 3 # 크기 # GPT 임베딩 크기는 12,288차원

#torch.manual_seed(123) # 시드 123개
#embedding_layer = torch.nn.Embedding(vocab_size, output_dim)
# print(embedding_layer.weight) # 가중치 출력

# 결과 :
# 6개 숫자(행)에 대한 3개의 임베딩 차원
# tensor([[ 0.3374, -0.1778, -0.1690],
#        [ 0.9178,  1.5810,  1.3010],
#        [ 1.2753, -0.2010, -0.1606],
#        [-0.4015,  0.9666, -1.1481],
#        [-1.1589,  0.3255, -0.6315],
#        [-2.8400, -0.7849, -1.4096]], requires_grad=True)

# print(embedding_layer(torch.tensor([3]))) # 토큰 ID 3의 암배당 백터
# 임베딩 층은 토큰 ID를 기반으로 가중치 행렬의 행을 추출하는 검색 연산 수행

# input_ids 에 적용 시
#print(embedding_layer(input_ids))

# tensor([[ 1.2753, -0.2010, -0.1606],
#         [-0.4015,  0.9666, -1.1481],
#         [-2.8400, -0.7849, -1.4096],
#         [ 0.9178,  1.5810,  1.3010]], grad_fn=<EmbeddingBackward0>)

# embedding_layer의 2, 3, 5, 1 에 대한 출력
# 토큰ID 2 -> 2행
# 토큰ID 3 -> 3행
# 토큰ID 5 -> 5행
# 토큰ID 1 -> 1행

#################################################
############### 임베딩 256 차원 (GPT3 : 12,288 차원)

vocab_size = 50257
output_dim = 256
token_embedding_layer = torch.nn.Embedding(vocab_size, output_dim)

# 토큰 ID를 256차원 벡터로 임베딩하는데 배치크기는 8이고 4개의 토큰씩 들어있다면
# 만들어진 벡터는 8 x 4 x 256이다.


tokenizer = Tokenizer()
tokenizer.file_path = "00_the-verdict.txt"   # 경로를 넣고
raw_text = tokenizer.open()                  # 파일을 읽어야 내용이 들어온다

max_length = 4
dataloader = create_dataloader_v1(
    raw_text, batch_size=8, max_length=max_length, stride=max_length, shuffle=False
)
data_iter = iter(dataloader)
inputs, targets = next(data_iter)

print("토큰 ID:\n", inputs)
print("\n입력 크기:\n", inputs.shape)

token_embeddings = token_embedding_layer(inputs)
print("====== 사이즈 ======")
print(token_embeddings.shape)

context_length = max_length