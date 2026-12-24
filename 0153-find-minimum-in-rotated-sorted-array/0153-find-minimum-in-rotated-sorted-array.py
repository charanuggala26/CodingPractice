class Solution:
    def findMin(self, nums: list[int]) -> int:
        l,h=0,len(nums)-1
        while(l<h):
            m=l+((h-l)//2)
            if nums[m]<nums[h]:
                h=m
            else:
                l=m+1
        return nums[l]