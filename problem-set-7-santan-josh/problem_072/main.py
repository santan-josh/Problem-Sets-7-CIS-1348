key = input().strip()

parts = key.split('-')

if len(parts) != 5:
    print("Invalid")
    exit()

letters = 0
digits = 0

for group in parts:
    if len(group) != 4:
        print("Invalid")
        exit()
    for ch in group:
        if ch.isalpha():
            letters += 1
        elif ch.isdigit():
            digits += 1
        else:
            print("Invalid")
            exit()

if letters >= 5 and digits >= 5:
    print("Valid")
else:
    print("Invalid")