class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        new_num = sorted(nums)
        store = set()
        for i in new_num:
            if i in store:
                return True
            else:
                store.add(i)
        return False