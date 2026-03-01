nums = input().split()


i = 0
while i < len(nums):
    nums[i] = int(nums[i])
    i += 1

n = len(nums) + 1


expected_sum = n * (n + 1) // 2

actual_sum = 0
j = 0
while j < len(nums):
    actual_sum += nums[j]
    j += 1


missing = expected_sum - actual_sum

print(missing)