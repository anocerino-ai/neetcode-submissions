class Solution:
    def isPalindrome(self, s: str) -> bool:
        # String is immutable -> convert to list of char
        chars = []
        for c in s:
            if c.isalnum():
                chars.append(c.lower())
        n = len(chars)
        if n<=1:
            return True 
        # Two pointer approach
        for left_ptr in range (n//2):
            right_ptr = n - 1 - left_ptr 
            if chars[left_ptr] != chars[right_ptr]:
                return False
        
        return True
        
