class Solution:
    def isPalindrome(self, s: str) -> bool:
        #for every n in array, please go to the n[n-1] of it and compare if it is the same. if every one is the same, then return true,, otgerwise false
        #now how to rememver what two pointer algo is and how to us
        left = 0
        right = len(s) - 1

        while left < right:
            if not s[left].isalnum():
                left += 1
                continue

            if not s[right].isalnum():
                right -= 1
                continue

            if s[left].lower() != s[right].lower():
                return False

            left += 1
            right -= 1

        return True