class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        ab=list(set(nums))
        for i in range(len(ab)):
            fre =0
            for num in nums:
                if num==ab[i]:
                    fre+=1
            if fre>len(nums)//2:
                return ab[i]
                

