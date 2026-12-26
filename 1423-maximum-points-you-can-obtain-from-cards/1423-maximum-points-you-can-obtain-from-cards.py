class Solution:
    def maxScore(self, cardPoints: list[int], k: int) -> int:
        max_sum=0
        leftsum=0
        rightsum=0
        for i  in range(k):
            leftsum+=cardPoints[i]
        max_sum=leftsum
        r=len(cardPoints)-1
        for i  in range(k-1,-1,-1):
            leftsum-=cardPoints[i]
            rightsum+=cardPoints[r]
            r-=1
            max_sum=max(max_sum,leftsum+rightsum)
        return max_sum