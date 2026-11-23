text=input("输入字符串：")
freq={}
for ch in text:
    if ch.isalnum():
        freq[ch]=freq.get(ch,0)+1
print("字母、数字频次：",freq)
