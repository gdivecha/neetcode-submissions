class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # Requirements:
        # - Given int array nums, return array output where output[i]
        #   is product of all elements of nums except nums[i]
        # - Solve without using division operator

        # Constraints:
        # - 2 <= nums.length <= 100,000
        # - -30 <= nums[i] <= 30
        # - Each product <= 32 bit int
        
        # Expected Behavior:
        # - e.g. nums = [1,2,4,6]
        #   - Left to rigth sweep ->  leftProduct = [ 1,  2,  8, 48]
        #
        #                                    nums = [ 1,  2,  4,  6]
        #                                  output = [48, 24, 12,  8]
        #
        #   - Right to left sweep -> rightProduct = [48, 48, 24,  6]
        # Notice:
        # - output = [48, 1x24, 2x6, 8]

        # Pseudocode:
        # - leftProds = [], leftRunningProduct = 1
        # - rightProds = [], rightRunningProduct = 1
        # - Iterate through nums left to right:
        #   - leftRunningProduct *= num
        #   - leftProds.add(leftRunningProduct)
        # - Iterate through nums right to left:
        #   - rightRunningProduct *= num
        #   - rightProds.add(rightRunningProduct)
        # - output = []
        # - Iterate through i from 0 to len(nums):
        #   - If i > 0
        #     - numsLeftProd = leftProds[i-1]
        #   - If i < (len(nums) - 1)
        #     - numsRightProd = rightProds[i+1]
        #   - output.append(numsLeftProd x numsRightProd)
        # - Return output

        leftProds = []
        rightProds = []
        leftRunningProduct = 1
        rightRunningProduct = 1

        for num in nums:
            leftRunningProduct *= num
            leftProds.append(leftRunningProduct)
        for num in reversed(nums):
            rightRunningProduct *= num
            rightProds.append(rightRunningProduct)
        rightProds.reverse()
        
        output = []
        for i in range(0,len(nums)):
            numsLeftProd = 1
            numsRightProd = 1
            if i > 0:
                numsLeftProd *= leftProds[i-1]
            if i < (len(nums) - 1):
                numsRightProd *= rightProds[i+1]
            output.append(numsLeftProd * numsRightProd)
        
        return output
