class Solution:
    def secondHighest(self, s: str) -> int:
        # Initialize variables to track the highest and second highest digits
        # Using -1 as sentinel value (no valid digit found)
        highest = second_highest = -1
      
        # Iterate through each character in the string
        for char in s:
            # Check if the current character is a digit
            if char.isdigit():
                # Convert the digit character to integer
                digit_value = int(char)
              
                # If current digit is greater than the highest seen so far
                if digit_value > highest:
                    # Update both: previous highest becomes second highest
                    second_highest = highest
                    highest = digit_value
                # If current digit is between second highest and highest (exclusive)
                elif second_highest < digit_value < highest:
                    # Update second highest
                    second_highest = digit_value
      
        # Return the second highest digit (-1 if not found)
        return second_highest
