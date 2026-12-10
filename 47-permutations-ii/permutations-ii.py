class Solution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        ans=[]
        for p in permutations(nums):
            if list(p) not in ans:
                 ans.append(list(p))
        return ans
