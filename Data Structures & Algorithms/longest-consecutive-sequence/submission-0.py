class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        dic = {}

        for i in nums:
            for key in dic.keys():
                if i==(key+1):
                    dic[key+1] = dic.pop(key) + 1
                    continue
            dic[i] = 1

        print(dic)

        return max_seq
            
