class Solution(object):
    def reverseWords(self, s):
        """
        :type s: str
        :rtype: str
        """
        # Split by single spaces and reverse the list; consecutive or edge spaces
        word = s.split(" ")[::-1]
        result = ""
        for i in range(len(word)):
            # Skip empty tokens created by leading, trailing, or multiple spaces.
            if(len(word[i].strip()) != 0):
                # Append the cleaned word followed by a single space delimiter.
                result += (word[i]).strip()
                result += " "
        return result.strip()

        