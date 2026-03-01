## Problem: Network Chain Traversal

### Description
Write a program that reads an array of integers representing a network and prints the sequence of indices visited when following the chain. Start at index 0 and follow the chain by reading the value at each index. If the value is -1, stop. Otherwise, move to the index indicated by that value. The chain is guaranteed to visit all nodes with no loops.

### Input Format
Single line containing space-separated integers

### Output Format
Print the indices visited in order, separated by spaces

### Examples

---
Input:
```
1 2 3 4 -1
```
Output:
```
0 1 2 3 4
```

---
Input:
```
3 2 4 1 -1
```
Output:
```
0 3 1 2 4
```

---
Input:
```
-1
```
Output:
```
0
```

---
Input:
```
1 2 -1
```
Output:
```
0 1 2
```

---
Input:
```
2 3 1 -1
```
Output:
```
0 2 1 3
```