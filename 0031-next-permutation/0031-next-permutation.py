class Solution(object):
    def nextPermutation(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        cdn = True
        for i in range(len(nums)-1,0,-1):
            if nums[i] > nums[i-1]:
                temp = None
                cdn = False
                for j in range(i,len(nums),1):
                    if nums[j] > nums[i-1]:
                        temp = j
                if temp is None :
                    nums[i],nums[i-1] = nums[i-1],nums[i]
                else:
                    nums[i-1],nums[temp] = nums[temp],nums[i-1]
                    left = i
                    right = len(nums) - 1
                    while left < right:
                        nums[left],nums[right] = nums[right], nums[left]
                        left += 1
                        right -= 1
                break
        if cdn:
            left = 0
            right = len(nums)-1
            while left < right :
                nums[left],nums[right] = nums[right], nums[left]
                left += 1
                right -= 1
            

