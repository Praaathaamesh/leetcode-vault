import math

class Solution:
    def countTriples(self, n: int) -> int:
        """
        Count the number of Pythagorean triples (a, b, c) where:
        - a^2 + b^2 = c^2
        - 1 <= a, b, c <= n
      
        Args:
            n: The upper bound for all values in the triple
          
        Returns:
            The count of valid Pythagorean triples
        """
        count = 0
      
        # Iterate through all possible values for 'a'
        for a in range(1, n):
            # Iterate through all possible values for 'b'
            for b in range(1, n):
                # Calculate the sum of squares
                sum_of_squares = a * a + b * b
              
                # Find the integer square root (potential value of 'c')
                c = int(math.sqrt(sum_of_squares))
              
                # Check if c is within bounds and forms a perfect square
                # (c^2 == a^2 + b^2)
                if c <= n and c * c == sum_of_squares:
                    count += 1
                  
        return count
