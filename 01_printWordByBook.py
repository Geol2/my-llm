with open("00_the-verdict.txt", "r", encoding="utf-8") as f:
        raw_text = f.read()
        print("총 문자개수 : ", len(raw_text))
        # print(raw_text[:99])