class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefixProductArray = [1]*len(nums)
        suffixProductArray = [1]*len(nums)

        for i in range(1,len(nums)):
            prefixProductArray[i] = nums[i-1]*prefixProductArray[i-1]

        for i in range(len(nums)-2,-1,-1):
            suffixProductArray[i] = nums[i+1]*suffixProductArray[i+1]

    

        result = []

        for i in range(len(nums)):
            result.append(prefixProductArray[i]*suffixProductArray[i])

        return result

        