class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        

        numSorted = 0

        n = len(nums)

        num0 = 0
        num1 = 0
        num2 = 0


        for i in nums:
            match i:
                case 0:
                    num0+=1
                case 1:
                    num1+=1
                case 2:
                    num2+=1
        
        numsCounted = 0
        for i in range(num0):
            nums[numsCounted] = 0
            numsCounted+=1
        
        for i in range(num1):
            nums[numsCounted] = 1
            numsCounted+=1
        
        for i in range(num2):
            nums[numsCounted] = 2
            numsCounted+=1







