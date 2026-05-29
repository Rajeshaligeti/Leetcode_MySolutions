class Solution:
    def findDuplicates(self, nums: List[int]) -> List[int]:
        seen=set()
        return [i for i in nums if i in seen or seen.add(i)]