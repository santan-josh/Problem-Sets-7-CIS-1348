text = input().strip()

if len(text) == 0:
    print("")
    exit()

result = text[0]
i = 1

while i < len(text):
    if text[i] != text[i - 1]:
        result += text[i]
    i += 1

print(result)
