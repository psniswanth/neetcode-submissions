class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        k=0
        j = 0

        max_sum = nums[0]
        curr_sum = 0

        for i in range(len(nums)):
            curr_sum += nums[i]

            if (curr_sum>max_sum):
                j = i
                max_sum = curr_sum
            elif (curr_sum<=0):
                k = i+1
                j = i+1
                curr_sum=0
            else:
                j = j + 1

        print(i,j,max_sum)

        return max_sum


