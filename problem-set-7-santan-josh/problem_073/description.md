## Problem: Word Intersection

### Description
Write a program that reads two lists of words and prints their intersection. The intersection should contain elements that appear in both lists, printed in alphabetical order. If there is no intersection, print "None".

### Input Format
First line: space-separated unique words
Second line: space-separated unique words

### Output Format
Print the intersection as space-separated words in alphabetical order, or "None" if empty

### Examples

---
Input:
```
apple banana carrot date eggplant
carrot date eggplant fig
```
Output:
```
carrot date eggplant
```

---
Input:
```
tomato potato onion garlic
apple banana cherry
```
Output:
```
None
```

---
Input:
```
eggplant apple carrot banana date
date carrot banana apple eggplant fig grape
```
Output:
```
apple banana carrot date eggplant
```

---
Input:
```
apple mango pear
banana cherry mango strawberry kiwi
```
Output:
```
mango
```

---
Input:
```
spinach kale broccoli lettuce
tomato pepper cucumber zucchini celery carrot
```
Output:
```
None
```
