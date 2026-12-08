class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        num_set=set(nums)

        lcs=0

        for num in num_set:
            if num-1 not in num_set:
                count=1
                current=num
                while current+1 in num_set:
                    current+=1
                    count+=1

                lcs=max(lcs,count)    
        return lcs

        