class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        if not str1 or not str2:
            return ""
        divisor = ""
        largest_divisor = ""
        first = second = 0
        while first < len(str1) and second < len(str2):
            if str1[first] == str2[second]:
                divisor += str1[first]
                if str1 == divisor * (len(str1)//len(divisor)) and str2 == divisor * (len(str2)//len(divisor)) :
                    largest_divisor = divisor
                first += 1
                second += 1
            else:
                break
        print(largest_divisor, divisor)
        return largest_divisor
