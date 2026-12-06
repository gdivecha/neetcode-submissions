class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # Expectations:
        # - Requirements:
        #   - Given an int array called heights where heights[i] represents
        #     the height of ith bar
        #   - Choose 2 bars to form a container
        #   - Return the maximum amount of water a container can store
        # - Constraints:
        #   - 2 <= height.length <= 100,000
        #   - 0 <= height[i] <= 10,000
        # - Extended Logic:
        #   - Amount of water is in 2D:
        #     - (Height of the shortest bar between 2 bars) x (the distance
        #       between the 2 bars)
        #   - Technically, 2 bars thata re rigth next to each other with 
        #     their distanes = 1 could also have the maximum amount of water
        #     stored between them given that their height is very big which
        #     means that we cannot just say that as the distanes of the 2
        #     bars gets smaller, it gets fartehr away from getting to the 
        #     maximum amount of water in the container
        # Pseudocode:
        # - Start at leftBar = 0 and rightBar = (len(heights) - 1)
        # - maximumAmount = 0
        # - While leftBar < rightBar:
        #   - currentAmount = 0
        #   - If heights[leftBar] < heights[rightBar]
        #     - currentAmount = heights[leftBar] x (rightBar - leftBar)
        #     - leftBar++
        #   - Otherwise if heights[leftBar] > heights[rightBar]
        #     - currentAmount = heights[rightBar] x (rightBar - leftBar)
        #     - rightBar--
        #   - Otherwise if heights[leftBar] == heights[rightBar]
        #     - currentAmount = heights[rightBar] x (rightBar - leftBar)
        #     - leftBar++
        #     - rightBar--
        #   - maximumAmount = max(maximumAmount,currentAmount)
        # - Return maximumAmount

        leftBar = 0
        rightBar = (len(heights) - 1)
        maximumAmount = 0

        while (leftBar < rightBar):
            currentAmount = 0
            if heights[leftBar] < heights[rightBar]:
                currentAmount = heights[leftBar] * (rightBar - leftBar)
                leftBar+=1
            elif heights[leftBar] > heights[rightBar]:
                currentAmount = heights[rightBar] * (rightBar - leftBar)
                rightBar-=1
            else:
                currentAmount = heights[rightBar] * (rightBar - leftBar)
                leftBar+=1
                rightBar-=1
            maximumAmount = max(maximumAmount,currentAmount)
        
        return maximumAmount