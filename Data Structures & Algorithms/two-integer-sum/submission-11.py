class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}

        for i , n in enumerate(nums):
            desired = target - n
            if desired in hashmap:
                return [hashmap[desired] ,i ]

            hashmap[n] = i
        return 