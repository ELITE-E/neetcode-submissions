class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        len1,len2 = len(s1),len(s2)

        if len1 > len2 :
            return False

        need = [0]* 26 #Initialize an array with 26 zeros
        for char in s1:
            need[ord(char) - ord('a')] += 1

        deficit = len1

        for i ,char in enumerate(s2):
            idx = ord(char) - ord('a')
            if need[idx] > 0:
                deficit -= 1
            need[idx] -= 1

            if i >= len1:
                left_idx = ord(s2[i-len1]) - ord('a')
                need[left_idx] += 1
                if need[left_idx] > 0:
                    deficit += 1
            if deficit == 0:
                return True

        return False