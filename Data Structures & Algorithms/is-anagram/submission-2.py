class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False

        count=[0]*26
        for item in s:

            count[ord(item)-ord('a')]+=1
        for item in t:
            count[ord(item)-ord('a')]-=1
        return all(c==0 for c in count)

        