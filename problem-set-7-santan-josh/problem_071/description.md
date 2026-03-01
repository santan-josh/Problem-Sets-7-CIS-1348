## Problem: Phone Number Validator

### Description
Write a program that reads a phone number and checks if it matches the valid phone format. A valid phone number must have exactly 10 digits, may optionally start with country code +1, and may contain dashes or spaces as separators. Print "Valid" if all requirements are met, otherwise print "Invalid".

### Input Format
Single line containing a phone number string

### Output Format
Print "Valid" or "Invalid"

### Examples

---
Input:
```
1234567890
```
Output:
```
Valid
```

---
Input:
```
+1 123 456 7890
```
Output:
```
Valid
```

---
Input:
```
123-456-7890
```
Output:
```
Valid
```

---
Input:
```
+11234567890
```
Output:
```
Valid
```

---
Input:
```
123 456 7890
```
Output:
```
Valid
```

---
Input:
```
12345678
```
Output:
```
Invalid
```

---
Input:
```
+2 123 456 7890
```
Output:
```
Invalid
```

---
Input:
```
123-456-78901
```
Output:
```
Invalid
```

---
Input:
```
abc-def-ghij
```
Output:
```
Invalid
```
