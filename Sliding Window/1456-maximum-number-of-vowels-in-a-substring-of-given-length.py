class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        start= 0
        end = start + k - 1
        count = 0
        max_count = 0
        vowels = ['a', 'e', 'i', 'o', 'u']
        if len(s) == 1:
            if s[0] in vowels:
                return 1
            return 0 
        for i in s[start: end + 1]:
            if i in vowels:
                count += 1 
        print (count)
        max_count = count
        while end < len(s)-1:
            start += 1
            end += 1
            if s[start - 1] in vowels:
                count -= 1
            if s[end] in vowels: 
                count += 1
            if count > max_count :
                max_count = count
        return max_count
                