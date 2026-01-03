class Solution {
    public boolean containsNearbyDuplicate(int[] nums, int k) {
        HashSet<Integer> seen = new HashSet<>();
        int l = 0;

        for (int i = 0; i < nums.length; i++) {
            if (i - l > k) {
                seen.remove(nums[l]);
                l++;
            }
            if (seen.contains(nums[i])) {
                return true;
            }

            seen.add(nums[i]);
        }
        return false;
    }
}

        
    
