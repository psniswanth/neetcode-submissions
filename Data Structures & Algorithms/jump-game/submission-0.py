class Solution:
    def canJump(self, nums: List[int]) -> bool:
        l = len(nums)-1
        goal = l

        if (l==0):
            return True

        for i in range(l-1,-1,-1):
            if (i+nums[i]>=goal):
                goal = i

        if goal==0:
            return True
        else:
            return False
        

                