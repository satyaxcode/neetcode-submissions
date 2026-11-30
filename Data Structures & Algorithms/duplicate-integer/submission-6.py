class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        uniqList = []
        for num in nums:
            if num not in uniqList:
                uniqList.append(num)
            else:
                return True
        return False