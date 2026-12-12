class Solution {
    public long maxProduct(int[] nums) {
        // Sort the array so the smallest values are at the front
        // and the largest values are at the back.
        Arrays.sort(nums);
        int length = nums.length;

        // The two smallest values (could be negative).
        long smallest = nums[0];
        long secondSmallest = nums[1];

        // The two largest values.
        long secondLargest = nums[length - 2];
        long largest = nums[length - 1];

        // Fixed scaling factor applied to each candidate product.
        final int scale = 100000;

        // Candidate 1: product of the two smallest values
        // (two negatives can yield a large positive product).
        long productSmallest = smallest * secondSmallest * scale;

        // Candidate 2: product of the two largest values.
        long productLargest = secondLargest * largest * scale;

        // Candidate 3: mix of the smallest and the largest,
        // negating to capture another possible maximum.
        long productMixed = -smallest * largest * scale;

        // Return the maximum among the three candidates.
        return Math.max(Math.max(productSmallest, productLargest), productMixed);
    }
}
