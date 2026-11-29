class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # Expectations:
        # - Requirements:
        #   - Array og integers called nums passed in
        #   - Return length of largest consecutive sequence of elements
        #   - Consecutive sequence of elements = Each element is exactly
        #     1 greater than previous element
        #   - nums is unsorted
        #   - Write O(N) time algorithm
        # - Behavior:
        #   - e.g. nums = [2,20,4,10,3,4,5] -> return 4 because
        #     2,3,4,5 are longest consecutive element sequence
        #   - Notice: Elements can be repeated within meaning we should
        #             first try to find all distinct elements
        # - Observation:
        #   - Elements can be duplicates so a set can be used to find
        #     unique elements
        #   - A sequence has to start at a specific number which
        #     has no previous number meaning we can find all numbers
        #     from the set that should be starting points
        #   - For all the starter numbers, we then iterate from
        #     that number one by one through to next number
        #     and we keep doing that until a sequence is broken and then 
        #     we move onto the next starter and do the same
        #   - We keep track of the largest length while doing so

        # Pseudocode:
        # - uniqueNums = set()
        # - Iterate through nums and for each num:
        #   - Add the num to uniqueNums or we could directly turn the
        #     list into the set
        # - lengthOfLongestSequence = 0
        # - Iterate through each number in uniqueNums:
        #   - If (uniqueNum - 1) does not exist in uniqueNums:
        #     - currentNum = uniqueNum
        #     - currentSequenceLen = 1
        #     - While (uniqueNum + 1) exists in uniqueNums:
        #       - currentNum += 1
        #       - currentSequenceLen += 1
        #     - lengthOfLongestSequence = max(itself, currentSequenceLen)
        # - Return lengthOfLongestSequence
        
        uniqueNums = set(nums)
        longestSequenceLen = 0
        for uniqueNum in uniqueNums:
            if ((uniqueNum - 1) not in uniqueNums):
                currentNum = uniqueNum
                currentSequenceLen = 1
                while ((currentNum + 1) in uniqueNums):
                    currentNum += 1
                    currentSequenceLen += 1
                longestSequenceLen = max(
                    longestSequenceLen,
                    currentSequenceLen
                )
        return longestSequenceLen
