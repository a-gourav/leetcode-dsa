class Solution:
    def isPrefixString(self, s: str, words: List[str]) -> bool:
        """
        Check if string s can be formed by concatenating a prefix of the words array.
      
        Args:
            s: Target string to check
            words: List of words to concatenate
          
        Returns:
            True if s equals the concatenation of some prefix of words, False otherwise
        """
        target_length = len(s)
        current_length = 0
      
        # Iterate through words and accumulate their lengths
        for index, word in enumerate(words):
            current_length += len(word)
          
            # If accumulated length matches target string length
            if current_length == target_length:
                # Check if concatenation of words[0:index+1] equals s
                concatenated_string = "".join(words[:index + 1])
                return concatenated_string == s
          
            # If we've exceeded the target length, s cannot be formed
            if current_length > target_length:
                return False
      
        # If we've processed all words without matching the length, return False
        return False
