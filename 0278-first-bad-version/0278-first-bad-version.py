# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:


class Solution:
    def firstBadVersion(self, n: int) -> int:
        """
        Find the first bad version using the binary search template.
        Feasible condition: isBadVersion(mid) returns true
        """
        # Binary search template
        left, right = 1, n
        first_true_index = -1

        while left <= right:
            mid = (left + right) // 2

            # Feasible: is this version bad?
            if isBadVersion(mid):
                first_true_index = mid
                right = mid - 1  # Search for earlier bad version
            else:
                left = mid + 1

        return first_true_index
