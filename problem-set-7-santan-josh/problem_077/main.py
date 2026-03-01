text = input().strip()

chars = []
counts = []

i = 0
while i < len(text):
    ch = text[i]

    found = False
    j = 0
    while j < len(chars):
        if chars[j] == ch:
            counts[j] += 1
            found = True
            break
        j += 1

    # If not found, add new entry
    if not found:
        chars.append(ch)
        counts.append(1)

    i += 1

n = len(chars)
i = 0
while i < n - 1:
    j = 0
    while j < n - i - 1:
        if chars[j] > chars[j + 1]:
            # Swap chars
            temp = chars[j]
            chars[j] = chars[j + 1]
            chars[j + 1] = temp

            # Swap counts to match
            temp2 = counts[j]
            counts[j] = counts[j + 1]
            counts[j + 1] = temp2
        j += 1
    i += 1

# Output
i = 0
while i < len(chars):
    print(chars[i] + "\t" + str(counts[i]))
    i += 1