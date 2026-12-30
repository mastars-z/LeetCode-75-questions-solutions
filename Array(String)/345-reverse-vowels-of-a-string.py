class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels = ['a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U']
        s_vowels_reversed = [s[j] for j in range (len(s) - 1, -1, -1) if s[j] in vowels]
        output = ""
        first = 0
        for i in range (len(s)):
            if s[i] not in vowels:
                output += s[i]
            else:
                output += s_vowels_reversed[first]
                first += 1
        return output
        
        
