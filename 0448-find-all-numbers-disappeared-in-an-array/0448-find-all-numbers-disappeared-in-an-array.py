class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        n= len(nums)
        ls=[0]*n
        for i in range(n):
            ls[nums[i]-1]+=1
        ans=[]
        for i in range(n):
            if ls[i]==0:
                ans.append(i+1)
        return ans