"""
45. Jump Game II
(Difficulty: Medium)
You are given a 0-indexed array of integers nums of length n. You are initially positioned at index 0.
Each element nums[i] represents the maximum length of a forward jump from index i. In other words, if you are at index i, you can jump to any index (i + j) where:
    0 <= j <= nums[i] and
    i + j < n
Return the minimum number of jumps to reach index n - 1. The test cases are generated such that you can reach index n - 1.
"""


class Solution:
    """Time: 1.25 hours"""

    def loop(self, jump: int, jump_index: int, nums: list[int], count: int) -> int:
        count += 1  # increments counter
        if jump + jump_index >= len(nums) - 1:  # can we jump to end?
            return count
        max_index = jump_index + 1
        for i in range(
            jump_index + 1, jump + jump_index + 1
        ):  # looking at all possible jumps
            if (
                nums[max_index] + max_index < nums[i] + i
            ):  # finding index of largest jump
                max_index = i
        return self.loop(nums[max_index], max_index, nums, count)

    def jump(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return 0
        jump = nums[0]  # starting node
        jump_index = 0  # starting index
        counter = 0  # counter
        return self.loop(jump, jump_index, nums, counter)
