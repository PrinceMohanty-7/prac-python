def find_two_numbers(nums,target):
    left = 0
    right = len(nums) -1

    while right > left:
        total = nums[left] + nums[right]

        if total == target:
            return [nums[left], nums[right]]
        elif total < target:
            left += 1
        else:
            right -= 1
    return []

numbers = [1,3,5,6,8,11]
target = 14
result = find_two_numbers(numbers, target)
print(result)