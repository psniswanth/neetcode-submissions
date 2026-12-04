class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        def valid(l):
            if (l[0]>target[0] or l[1]>target[1] or l[2]>target[2]):
                return False
            else:
                return True

        for i in triplets:
            if not valid(i):
                triplets.remove(i)

        el = [False]*3
    
        
        for l in triplets:
            for i in range(3):
                if (l[i] == target[i]):
                    el[i] = True
                
        print(el)

        if False in el:
            return False
        else:
            return True
        