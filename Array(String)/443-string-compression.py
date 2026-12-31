class Solution:
    def compress(self, chars: list[str]) -> int:
        write_index = 0
        start = 0
        while start < len(chars):
                count = 0
                current = chars[start]
                while start < len(chars) and chars[start] == current:
                    count += 1
                    start += 1
                chars[write_index] = current
                write_index += 1

                if count > 1:
                    for i in str(count):
                        chars[write_index] = i
                        write_index += 1

        print(write_index)
        del chars[write_index: ]
        return len(chars)