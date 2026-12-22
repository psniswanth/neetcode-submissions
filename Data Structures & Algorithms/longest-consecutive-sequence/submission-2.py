class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums.sort()
        past_len = 1
        max_len = past_len
        
        if not nums:
            return 0

        print(nums)
        for i in range(1,len(nums)):
            if (nums[i]==nums[i-1]):
                continue
            if (nums[i]==nums[i-1]+1):
                past_len+=1
            else:
                print("upto: ",nums[i-1],"len: ",past_len)
                max_len = max(max_len,past_len)
                past_len = 1
                

        return max(max_len,past_len)



        