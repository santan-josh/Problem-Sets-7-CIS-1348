## Problem: License Key Validator

### Description
Write a program that reads a license key and checks if it matches the valid license key format. A valid license key must have 5 groups of 4 alphanumeric characters separated by dashes (e.g., XXXX-XXXX-XXXX-XXXX-XXXX), and must contain at least 5 letters and at least 5 digits total. Print "Valid" if all requirements are met, otherwise print "Invalid".

### Input Format
Single line containing a license key string

### Output Format
Print "Valid" or "Invalid"

### Examples

---
Input:
```
AB12-CD34-EF56-GH78-IJ90
```
Output:
```
Valid
```

---
Input:
```
ABCD-EFGH-1234-5678-90IJ
```
Output:
```
Valid
```

---
Input:
```
1A2B-3C4D-5E6F-7G8H-9I0J
```
Output:
```
Valid
```

---
Input:
```
ABCD-EFGH-IJKL-MNOP-QRST
```
Output:
```
Invalid
```

---
Input:
```
1234-5678-9012-3456-7890
```
Output:
```
Invalid
```

---
Input:
```
ABC1-DEF2-GHI3-JKL4-MN56
```
Output:
```
Valid
```

---
Input:
```
AB12-CD34-EF56-GH78
```
Output:
```
Invalid
```

---
Input:
```
AB12-CD34-EF56-GH78-IJ901
```
Output:
```
Invalid
```

---
Input:
```
AB12-CD34_EF56-GH78-IJ90
```
Output:
```
Invalid
```
