from collections import Counter

class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        n = len(hand)%groupSize
        
        if (n!=0):
            return False

        n = len(hand)/groupSize
        
        count = dict(Counter(hand))
        x = groupSize

        while (n!=0):
            min_ = min(hand)
            for i in range(x):
                c = count.get(min_+i,0)
                if c == 0:
                    return False
                else:
                    count[min_+i] -= 1
                    print(min_+i,end="")
                    hand.remove(min_+i)
            print()
            if hand: 
                min_ = min(hand)
            n -= 1


                

        return True

        
        