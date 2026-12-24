class Solution:
    def search(self, nums: list[int], target: int) -> int:
        l,h=0,len(nums)-1
        while(l<=h):
            m=l+((h-l)//2)
            if nums[m]==target:
                return m
            if nums[m]<nums[h]:
                if target<=nums[h] and target>nums[m]:
                    l=m+1
                else:
                    h=m
            else:
                if target <nums[m] and target >=nums[l]:
                    h=m
                else:
                    l=m+1
        return -1