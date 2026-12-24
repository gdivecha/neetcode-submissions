class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # Expectations:
        # - Requirments:
        #   - Given an array of length n originally sorted in ascending
        #     order
        #   - Now rotated between 1 and n times
        #   - Given this array nums and an integer target, return 
        #     the index of target within nums, or -1 if it is not present
        # - Constraints:
        #   - 1 <= nums.length <= 1000
        #   - -1000 <= nums[i] <= 1000
        #   - -1000 <= target <= 1000
        #   - All values of nums are unique.
        #   - nums is an ascending array that is possibly rotated.
        # - Extended Logic:
        #   - If the length of nums is 1:
        #     - Return 0
        #   - Otherwise:
        #     - i = 0
        #     - j = len(nums) - 1
        #     - If nums[i] < nums[j]:
        #       - If i and j are adjacent:
        #         - If nums[i] is the target, then return i
        #         - Else if nums[j] is the target, then return j
        #         - Else if neither are target, then return -1
        #       - Otherwise if i and j are not adjacent:
        #         - We get the middle element between i and j:
        #           - middleIndex = (i+j)//2
        #         - If nums[middleIndex] is the target:
        #           - Then return the middleIndex
        #         - Else if nums[middleIndex] < target:
        #           - Return middleIndex + search(nums[middleIndex:j+1])
        #         - Else if nums[middleIndex] > target:
        #           - Return i + search(nums[i:middleIndex+1])
        #     - Otherwise if nums[i] > nums[j]:
        #       - If i and j are adjacent:
        #         - If nums[i] is the target, then return i
        #         - Else if nums[j] is the target, then return j
        #         - Else if neither are target, then return -1
        #       - Otherwise if i and j are not adjacent:
        #         - If nums[i] < target: 
        #           - e.g. nums = [3,4,5,6,1,2] and target is 5:
        #             - We need to keep i the same and move j to the left
        #           - Get Middle number between i and j
        #           - If nums[middleIndex] is target:
        #             - Then return middleIndex
        #           - Else if nums[middleIndex] < target:
        #             - Return middleIndex + search(nums[middleIndex:j+1])
        #           - Else if nums[middleIndex] > target:
        #             - Return i + search(nums[i:middleIndex+1])
        #         - Else if nums[i] > target:
        #           - e.g. nums = [3,4,5,6,1,2] and target is 1:
        #             - We need to keep j same and move i to the right
        #           - Get middle number between i and j
        #           - ...
        
        i = 0
        j = len(nums) - 1
        while (i <= j):
            middle = (i + j) // 2
            if (nums[middle] == target):
                return middle
            elif (nums[i] <= nums[middle]):                 # left half is sorted
                if (nums[i] <= target < nums[middle]):
                    j = middle - 1
                else:
                    i = middle + 1
            else:                                           # right half is sorted
                if (nums[middle] < target <= nums[j]):
                    i = middle + 1
                else:
                    j = middle - 1
        return -1