class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_len=0
        r=0
        l=0
        hash={}
        while r<len(s):
            if s[r] not in hash:
                hash[s[r]]=r
                max_len=max(max_len,r-l+1)
                r+=1
            else:
                l=max(l,hash[s[r]]+1)
                max_len=max(max_len,r-l+1)
                hash[s[r]]=r
                r+=1
        return max_len