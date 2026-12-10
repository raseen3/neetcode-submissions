class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        max_seq = 1
        if len(nums) == 0:
            return 0
        for e in nums:
            curr_seq = 1
            if e - 1 not in nums_set:
                while e + 1 in nums_set:
                    e += 1
                    curr_seq += 1
                if curr_seq > max_seq:
                    max_seq = curr_seq
        return max_seq