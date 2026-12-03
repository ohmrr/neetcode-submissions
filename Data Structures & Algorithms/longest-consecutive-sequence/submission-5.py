class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        longest = 0

        for n in nums:
            # skip if the number before this one is in the set
            # this means that the number does not start the sequence
            if n - 1 in s:
                continue

            length = 1
            i = n
            while i + length in s:
                length += 1

            longest = max(length, longest)

        return longest