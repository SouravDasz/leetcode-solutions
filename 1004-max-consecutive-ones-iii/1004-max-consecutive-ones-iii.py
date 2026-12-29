class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        r=0
        l=0
        max_len=0
        count=0
        while (r<len(nums)):
            if nums[r]==0:
                count+=1
            if count>k:
                if nums[l]==0:
                    count-=1
                l+=1
            if count<=k:
                max_len=max(max_len,r-l+1)
            r+=1
        return max_len