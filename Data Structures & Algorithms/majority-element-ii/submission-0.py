class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        last=[]
        for i in set(nums):
            freq=0
            for num in nums:
                if num == i:
                    freq+=1
            if freq>len(nums)//3:
                last.append(i)   
        return last

