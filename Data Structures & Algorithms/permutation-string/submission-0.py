class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1)>len(s2):
            return False
        window_size=len(s1)
        s1_count={}
        window_count={}

        for char in s1:
            s1_count[char]=s1_count.get(char,0)+1

        for i in range(window_size):
            char=s2[i]
            window_count[char]=window_count.get(char,0)+1

        if s1_count==window_count:
            return True

        left=0
        right=window_size-1

        while right<len(s2)-1:

            window_count[s2[left]]-=1

            if window_count[s2[left]] == 0:
                del window_count[s2[left]]


            left+=1
            right+=1

            window_count[s2[right]]=window_count.get(s2[right],0)+1

            if window_count==s1_count:
                return True

        return False    
        
              




        