class Solution(object):
    def containsNearbyDuplicate(self, nums, k):
        seen=set()
        l=0
        for i in range(len(nums)):
            if i - l > k:
                seen.remove(nums[l])
                l+=1
            if nums[i] in seen :
                return True
            seen.add(nums[i])
        return False
        