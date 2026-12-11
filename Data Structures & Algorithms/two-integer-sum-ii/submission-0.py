class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        #non decreasing order?so it can be the same or larger in the next item?

        left = 1
        right = len(numbers) 

        # get the values at tehse indicies. if the value is higher than the target, have right go down, else left goes up 

        while left < right:
            val = numbers[left - 1] + numbers[right -1]
            if val != target:
                if val > target:
                    right = right - 1
                if val < target:
                    left = left + 1
            else: return [left, right]
        