nums = input().split()

i = 0
while i < len(nums):
    nums[i] = int(nums[i])
    i += 1

index = 0
result = ""

while index != -1:
    if len(result) > 0:
        result += " "
    result += str(index)
    index = nums[index]

print(result)