class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # Expectations:
        # - Requirements:
        #   - Given an integer array called nums
        #   - Return all triplets [nums[i], nums[j], nums[k]] were
        #     nums[i] + nums[j] + nums[k] == 0
        #   - i, j and k are all distinct and never equal
        #   - Output should not contain duplicate triplets
        #   - Return triplets in any order
        # - Constraints:
        #   - 3 <= nums.length <= 3000
        #   - -10^5 <= nums[i] <= 10^5

        # Approaches:
        # - Brute Force Approach:
        #   - O(N^3) approach where I iterate through the nums array
        #     and per num:
        #     - I iterate through each remaining num and for each num:
        #       - I iterate through each remaining num and for each triplet:
        #         - Check if the triplet when summed is eual to 0
        # - Optimized Approach:
        #   - Sort the nums array in ascending order which is O(NlogN) time
        #     - e.g. nums = [-1,0,1,2,-1,-4] -> [-4,-1,-1,0,1,2]
        #   - Create a triplets array = []
        #   - Iterate through each num in nums which is O(N):
        #     - Point i = index right after that num
        #     - Point j = last index of nums
        #     - Get the duality of the current number: e.g. -4 -> +4
        #     - Get the sum of nums[i] + nums[j]
        #       - If that sum == the duality:
        #         - triplets = all three numbers tat make that sum == 0
        #       - Else if the sum > the duality:
        #         - j--
        #         - Since the nums array is sorted, the only way to lower the
        #           total sum is by making the j go to a lower number
        #       - Else if the sum < the duality:
        #         - i++
        #         - Since the nums array is sorted, the only way to up the
        #           total sum is by making the i go to a higher number
        #   - Return the triplets array
        #   - O(NlogN + N^2) = O(N^2) time complexity and O(1) space complexity

        nums.sort()
        n = len(nums)
        triplets = set()
        print(nums)
        for current in range(0,n-2):
            i = current + 1
            j = n - 1
            currentDuality = -(nums[current])
            while (i<j):
                pairSum = nums[i] + nums[j]
                if pairSum == currentDuality:
                    triplet = tuple([nums[current],nums[i],nums[j]])
                    if triplet not in triplets:
                        triplets.add(triplet)
                    j-=1
                    i+=1
                elif pairSum > currentDuality:
                    j-=1
                elif pairSum < currentDuality:
                    i+=1
        return list(triplets)
