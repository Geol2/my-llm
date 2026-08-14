from v1.CreateDataLoaderV1 import create_dataloader_v1

with open("00_the-verdict.txt", "r", encoding="utf-8") as f:
    raw_text = f.read()

#dataloader = create_dataloader_v1(
#    raw_text, batch_size=1, max_length=4, stride=1, shuffle=False
#)

#data_iter = iter(dataloader)
#first_batch = next(data_iter)
#print("== 입력 토큰 ==, == 출력 토큰 ==")
#print(first_batch)

#second_batch = next(data_iter)
#print(second_batch)
#print("== 입력 토큰 ==, == 출력 토큰 ==")
#print(second_batch)

dataloader = create_dataloader_v1(
    raw_text, batch_size=8, max_length=4, stride=4,
    shuffle=False
)

data_iter = iter(dataloader)
inputs, targets = next(data_iter)
print("입력:\n", inputs)
print("\n타겟:\n", targets)