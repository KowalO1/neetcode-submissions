class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        counter = set()
        for i in nums:
            counter.add(i)
        if len(counter) < len(nums):
            return True
        return False
