class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # dict of arrays
        #have a dict of all the sequences, it must make a new sequence if the list is doing what it is supposed to for example if arr value 0 and n-1 (both plus minus 1) are not the value of the value.
        values = set(nums)
        longest = 0

        for num in values:
            # Start counting only at the beginning of a sequence.
            if num - 1 not in values:
                length = 1

                # Keep checking for the next consecutive number.
                while num + length in values:
                    length += 1

                # Keep the largest length found so far.
                if length > longest:
                    longest = length

        return longest