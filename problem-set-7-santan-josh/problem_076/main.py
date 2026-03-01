text = input().strip()
ch = input().strip()

indexes = ""
i = 0

while i < len(text):
    if text[i] == ch:
        if len(indexes) > 0:
            indexes += " "
        indexes += str(i)
    i += 1

if len(indexes) == 0:
    print()
else:
    print(indexes)