class Solution(object):
    def mergeAlternately(self, word1, word2):
        """
        :type word1: str
        :type word2: str
        :rtype: str
        """
        # Accumulates the merged characters in alternating order
        output = ""
        # Loop up to the longer string so we don't miss leftover characters
        longest = max(len(word1), len(word2))
        for i in range(longest):
            # Take a character from word1 first, if index i is still in bounds
            if len(word1) > i:
                output += word1[i]
            # Then take a character from word2, if index i is still in bounds
            if len(word2) > i:
                output += word2[i]
        return output