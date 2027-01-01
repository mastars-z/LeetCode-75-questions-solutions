class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        unique = {}
        occurrences = []
        for i in arr:
            if i in unique:
                unique[i] += 1
            else:
                unique[i] = 1
        for j in unique:
            occurrences.append(unique[j])
        occurrence_set = set(occurrences)
        if len(occurrences) == len(occurrence_set):
            return True
        else:
            return False