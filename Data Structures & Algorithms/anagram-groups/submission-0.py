def create_tuple(word):
    l = [0]*26

    for i in word:
        index = ord(i) - ord('a')
        l[index]+=1
    
    return tuple(l)

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dictt = {}
        for i in strs:
            key = create_tuple(i)
            if dictt.get(key,-1)!=-1:
                dictt[key].append(i)
            else:
                dictt[key] = [i]

        result = []

        for key in dictt:
            result.append(dictt[key])
        return result