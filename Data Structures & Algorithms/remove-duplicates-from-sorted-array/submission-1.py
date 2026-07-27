class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        k = sorted(set(nums))
        u= sorted(set(nums))
        nums[:len(u)] = u
        return len(u)