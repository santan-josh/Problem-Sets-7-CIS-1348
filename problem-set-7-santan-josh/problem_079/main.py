text = input().strip()

result = ""
i = 0
while i < len(text):
    # Check for <br>
    if i + 3 <= len(text) and text[i:i+4] == "<br>":
        result += "\n"
        i += 4
    # Check for <br/>
    elif i + 4 <= len(text) and text[i:i+5] == "<br/>":
        result += "\n"
        i += 5
    # Check for <br />
    elif i + 4 <= len(text) and i + 5 <= len(text) and text[i:i+5] == "<br />":
        result += "\n"
        i += 5
    else:
        result += text[i]
        i += 1

print(result)