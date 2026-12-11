class Solution:
    def getSum(self, a: int, b: int) -> int:
        limit = 1 << 32        # 2^32 (total 32-bit range)
        max_pos = (1 << 31) - 1  # 2^31 - 1 (largest positive number)   
        for _ in range(32):
            carry = ((a & b) << 1) 
            a = (a ^ b)
            b = carry
            
        a = a % limit          # Keep only the last 32 bits
        if a > max_pos:        # If it's too big to be positive...
            a -= limit         # ...shift it into negative range
        return a