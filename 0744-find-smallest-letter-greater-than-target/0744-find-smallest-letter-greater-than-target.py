class Solution:
    def nextGreatestLetter(self, nums: list[str], target: str) -> str:
        n= len(nums)
        low,high= 0, n-1
        while(low<=high):
            mid = low+ (high-low)//2
            if nums[mid]<=target:
                low= mid+1
            elif nums[mid]>target:
                high= mid-1
        return nums[low%n]