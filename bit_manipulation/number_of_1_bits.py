"""
Run in the neetcode text editor.
"""
class Solution:
  
  # Brute force solution
  # def hammingWeight(self, n: int) -> int:
  #   n = bin(n)
  #   res = 0

  #   for c in n:
  #     if c == '1':
  #       res +=1
    
  #   return res
  
  
  # Bit manipulation solution 1 | Time: O(1), Space: O(1)
  def hammingWeight(self, n: int) -> int:
    res = 0
    while n:
      res += n % 2
      n = n >> 1
    return res

  
  # Bit manipulation solution 2 (best) | Time: O(1), Space: O(1)
  # def hammingWeight(self, n: int) -> int:
  #   res = 0
  #   while n:
  #     n &= n - 1  # removes the rightmost 1 bit from n
  #     res += 1
  #   return res