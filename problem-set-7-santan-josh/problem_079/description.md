## Problem: HTML to Text Newlines

### Description
Write a program that reads a string containing HTML line breaks and converts them to text newlines. HTML line breaks can appear in three forms: `<br>`, `<br/>`, or `<br />`. Replace all occurrences of these HTML tags with a newline `\n`.

### Input Format
Single line containing a string with zero or more HTML line break tags

### Output Format
Print the string with all HTML line breaks replaced by `\n`

### Examples

---
Input:
```
Hello<br>World
```
Output:
```
Hello
World
```

---
Input:
```
First line<br/>Second line<br />Third line
```
Output:
```
First line
Second line
Third line
```

---
Input:
```
No line breaks here
```
Output:
```
No line breaks here
```

---
Input:
```
Multiple<br><br>consecutive<br/><br />breaks
```
Output:
```
Multiple

consecutive

breaks
```

---
Input:
```
Line 1<br>Line 2<br/>Line 3<br />Line 4
```
Output:
```
Line 1
Line 2
Line 3
Line 4
```
