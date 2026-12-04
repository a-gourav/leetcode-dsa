class Solution {
    /**
     * Finds the first index i (scanning from both ends toward the center)
     * at which the character from the front matches the character from the back.
     *
     * @param s the input string
     * @return the first matching index, or -1 if no such index exists
     */
    public int firstMatchingIndex(String s) {
        // Total length of the string.
        int length = s.length();

        // Iterate from the start up to (and including) the middle of the string.
        // The "+ 1" ensures the middle character is checked for odd-length strings.
        for (int i = 0; i < length / 2 + 1; ++i) {
            // Compare the character at position i (from the left)
            // with its mirror character at position length - i - 1 (from the right).
            if (s.charAt(i) == s.charAt(length - i - 1)) {
                // Return the index as soon as a match is found.
                return i;
            }
        }

        // No matching index was found.
        return -1;
    }
}
