password = input()

hasupper = False
hasdigit = False
hasalphanum = False

for letter in password:
    if letter.isupper():
        hasupper = True
    if letter.isdigit():
        hasdigit = True
    if not letter.isalnum():
        hasalphanum = True

if hasupper and hasdigit and hasalphanum:
    print("Valid")
else:
    print("Invalid")