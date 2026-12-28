class Solution:
    def isPalindrome(self, s: str) -> bool:
        chars = list(s)
        
        for i in range(len(chars)):
            if (not chars[i].isalnum()) or chars[i].isspace():
                chars[i] = ""
            

        strr = "".join(chars).lower()

        left = 0
        right = len(strr)-1

        
        print(strr)
        while left<right:
            if not (strr[left]==strr[right]):
                return False
            left +=1
            right -= 1

  



        return True