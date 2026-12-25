class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        r=0
        l=0
        m_len=float("inf")
        total=0
        while (r<len(nums)):
            total+=nums[r]
            while total>=target:
                m_len=min(m_len,r-l+1)
                total-=nums[l]
                l+=1
            r+=1
        if m_len==float("inf"):
            return 0
        else:
            return m_len