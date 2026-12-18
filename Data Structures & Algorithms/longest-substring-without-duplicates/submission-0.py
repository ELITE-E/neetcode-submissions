class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
         res = 0 
         l = 0 
         charSet = set()

         for r in range(len(s)) :
             while s[r] in charSet:
                charSet.remove(s[l])
                l += 1

             charSet.add(s[r])
             res = max(res,r-l+1)
         return res


        #  for i in range(len(s)):
        #      charSet = set()                l += 1



        #      for j in range(i,len(s)):
                
        #         if s[j] in charSet:
        #             break
        #         charSet.add(s[j])
        #         res = max(res,len(charSet))
        #  return res 

