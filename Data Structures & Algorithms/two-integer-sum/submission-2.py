from collections import Counter

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        count = dict(Counter(nums))
        
        print(count)

        a = None
        b = None
        for i in range(len(nums)):
            required = target - nums[i]

            count[nums[i]] -= 1
            if count.get(required,0)>0:
                a = i

                if nums[i]!=required:
                    b = nums.index(required)
                else:
                    b = nums.index(required,nums.index(required)+1)

                return [a,b]
            count[nums[i]] += 1
        

        return [-1,-1]



