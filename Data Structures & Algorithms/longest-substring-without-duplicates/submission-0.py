class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left=0
        char_set=set()
        max_length=0
        

        for char in s:
            while char in char_set:
                char_set.remove(s[left])
                left+=1

            char_set.add(char)
            max_length=max(max_length,len(char_set))

        return max_length    
        