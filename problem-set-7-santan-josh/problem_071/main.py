phone = input().strip()

digits = ""
i = 0

# Optional country code check
if len(phone) > 0 and phone[0] == '+':
    if len(phone) > 1 and phone[1] == '1':
        i = 2  # skip +1
    else:
        print("Invalid")
        exit()

# collect digits and check for invalid characters
while i < len(phone):
    ch = phone[i]
    if ch.isdigit():
        digits += ch
    elif ch != '-' and ch != ' ':
        print("Invalid")
        exit()
    i += 1

# now check if we have exactly 10 digits
if len(digits) == 10:
    print("Valid")
else:
    print("Invalid")
