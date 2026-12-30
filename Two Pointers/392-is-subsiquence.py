class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        if(len(s) == 0):
            return True
        first, second = 0 , 0
        exist = False
        for i in range(len(t)):
            if first < len(s) :
                if(s[first] == t[second]):
                    exist = True
                    first +=1
                else:
                    exist = False
                second += 1
            if second == len(t) and first != len(s):
                exist = False
            
        return exist