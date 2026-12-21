class Solution:
    def findMin(self, nums: List[int]) -> int:
        # Expectations:
        # - Requirments:
        #   - Given an array of length n which was originally sorted in
        #     ascending order
        #   - It has now ben rotatd between 1 and n times
        #   - Assuming all elements in rotate sorted array nums are
        #     unique, return the minimum element of this array
        #   - Find O(logn) time solution
        # - Constraints:
        #   - 1 <= nums.length <= 1000
        #   - -1000 <= nums[i] <= 1000
        # - Extended logic;
        #   - If we take i = an index in the array and j = index later in 
        #     the array
        #     - If nums[i] < nums[j]:
        #       - Since originally ascending num array was rotated
        #         x times (between 1 & n) -> Pick nums[i] = minimum
        #     - If nums[i] > nums[j]:
        #       - We check if i and j are adjacent
        #         - If adjacent -> Pick nums[j] = minimum
        #         - If not adjacent:
        #           - Check middle number between i and j:
        #             - If nums[i] < that middle number:
        #               - Then We do the same operation but where
        #                 i is now that middle number's index
        #                 and j stays unchanged
        #             - If nums[i] > that middle number:
        #               - Since that middle number and nums[j] are both
        #                 smaller than nums[i], and there is an ascending
        #                 order, that means that middle number < nums[j]
        #               - So i stays the same and j = that middle number's
        #                 index
        #   - How to check the middle between 2 indices:
        #     - If we have nums = [5,1,2,3,4]
        #       - i = 1 and j = 4
        #       - nums[i] = 2 and nums[j] = 4
        #       - We want middle = 2
        #       - We do (i + j)//2 -> (1 + 4)//2 -> 5//2 -> 2
        
        n = len(nums)
        if n == 1:
            return nums[0]
        
        i = 0
        j = n - 1

        if nums[i] < nums[j]:
            return nums[i]
        elif nums[i] > nums[j]:
            if (j == (i+1)):
                return nums[j]
            else:
                middleIndex = (i+j)//2
                if nums[i] < nums[middleIndex]:
                    return self.findMin(nums[middleIndex:j+1])
                elif nums[i] > nums[middleIndex]:
                    return self.findMin(nums[i:middleIndex+1])