# LeetCode 167
# Problem: Two Sum II - Input Array Is Sorted
# Topic: Two Pointers
# Difficulty: Medium
# Time Complexity: O(n)
# Space Complexity: O(1)

class Solution:
    def twoSum(self, numbers, target):
        left = 0
        right = len(numbers) - 1

        while left < right:
            current_sum = numbers[left] + numbers[right]

            if current_sum == target:
                return [left + 1, right + 1]

            elif current_sum < target:
                left += 1

            else:
                right -= 1


# Example Usage
numbers = [2, 7, 11, 15]
target = 9

obj = Solution()
result = obj.twoSum(numbers, target)

print("Output:", result)