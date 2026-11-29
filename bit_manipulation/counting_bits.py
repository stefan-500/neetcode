from typing import List

"""
Run in the neetcode text editor.
"""
class Solution:

  # Brute force solution
  # def countBits(self, n: int) -> List[int]:

  #   output = []
  #   for num in range(n + 1):
  #     ones = 0
  #     while num:
  #       num = num & (num - 1)
  #       ones += 1
  #     output.append(ones)
    
  #   return output


  # Bit manipulation solution | Time: O(n), Space: O(n)
  def countBits(self, n: int) -> List[int]:
    dp = [0] * (n + 1)
    offset = 1

    for num in range(1, n + 1):
      if offset * 2 == num:
        offset = num    # update MSB 1 value
      dp[num] = 1 + dp[num - offset]
        
    return dp