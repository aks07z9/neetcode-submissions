class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        for x in set(nums):
            fre = 0

            for num in nums:
                if num == x:
                    fre += 1

            if fre > len(nums) // 2:
                return x

