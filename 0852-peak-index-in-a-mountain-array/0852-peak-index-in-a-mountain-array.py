class Solution:
    def peakIndexInMountainArray(self, arr: list[int]) -> int:
        l,h= 1, len(arr)-2
        while l<=h:
            m= l+((h-l)//2)
            if arr[m+1]<arr[m] and arr[m-1]<arr[m]:
                return m
            elif arr[m+1]>arr[m] and arr[m-1]<arr[m]:
                l=m+1
            else:
                h=m-1
