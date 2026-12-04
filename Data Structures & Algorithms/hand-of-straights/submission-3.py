from collections import Counter

class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if (len(hand)%groupSize!=0):
            return False

        n = len(hand)/groupSize
        
        count = dict(Counter(hand))
        x = groupSize

        while (n!=0):
            non_zero_keys = [k for k, v in count.items() if v != 0]
            min_ = min(non_zero_keys)

            for i in range(x):
                c = count.get(min_+i,0)
                if c == 0:
                    return False
                else:
                    count[min_+i] -= 1
                    #print(min_+i,end="")
                    
            #print()
            
            n -= 1


                

        return True

        
        