list1 = input().split()
list2 = input().split()

common = []

for word1 in list1:
    for word2 in list2:
        if word1 == word2:
            common.append(word1)

n = len(common)
for i in range(n):
    for j in range(0, n - i - 1):
        if common[j] > common[j + 1]:
            temp = common[j]
            common[j] = common[j + 1]
            common[j + 1] = temp

if len(common) == 0:
    print("None")
else:
    print(" ".join(common))