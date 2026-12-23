class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        
        def check(i,cgas,start,flag):
            if (cgas<0):
                return -1

            if (i==start and flag):
                return i

            cgas += gas[i]
            cgas -= cost[i]

            print("i: ",i," cgas: ",cgas)
            
            return check((i+1)%(len(gas)),cgas,start,1)



        for i in range(len(gas)):
            if (cost[i]<=gas[i]):
                if (check(i,0,i,0)!=-1):
                    return check(i,0,i,0)
            else:
                continue

        return -1