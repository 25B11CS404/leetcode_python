class Solution:
    def isPalindrome(self, x: int) -> bool:
        # negative or ends with 0 but not 0 itself
        if x < 0 or (x % 10 == 0 and x != 0):
            return False
        
        reversed_half = 0
        
        # reverse half of the digits
        while x > reversed_half:
            reversed_half = reversed_half * 10 + x % 10
            x //= 10
        
        # even digits: x == reversed_half
        # odd digits:  x == reversed_half // 10
        return x == reversed_half or x == reversed_half // 10