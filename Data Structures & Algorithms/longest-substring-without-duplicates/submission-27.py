class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # Expectations:
        # - Requirements:
        #   - Input = string s
        #   - Return length of longest substring w/o duped chars
        #   - Substring = contiguous sequence of characters within s
        # - Constraints:
        #   - 0 <= s.length <= 50,000
        #   - s may consist of printable ASCII characters\
        # - Behavior:
        #   - e.g. s = "zxyzxyz"
        #     - @ i = 0 -> s[0] = z -> subStr = z
        #     - @ i = 1 -> s[1] = x -> subStr = zx
        #     - @ i = 2 -> s[2] = y -> subStr = zxy
        #     - @ i = 3 -> s[3] = z -> subStr = xyz
        #     - @ i = 4 -> s[4] = x -> subStr = yzx
        #     - @ i = 5 -> s[5] = y -> subStr = zxy
        #     - @ i = 6 -> s[6] = z -> subStr = xyz
        #   - e.g. s = "zxyzabcxz"
        #     - @ i = 0 -> s[0] = z -> subStr = z
        #     - @ i = 1 -> s[1] = x -> subStr = zx
        #     - @ i = 2 -> s[2] = y -> subStr = zxy
        #     - @ i = 3 -> s[3] = z -> subStr = xyz
        #     - @ i = 3 -> s[4] = a -> subStr = xyza
        #     - @ i = 4 -> s[5] = b -> subStr = xyzab
        #     - @ i = 5 -> s[6] = c -> subStr = xyzabc
        #     - @ i = 6 -> s[7] = x -> subStr = yzabcx
        #     - @ i = 7 -> s[8] = z -> subStr = abcxz
        
        # Pseudocode:
        # - Create an in var called longestSubStrLen = 0
        # - Create an in var called currentSubStrLen = 0
        # - Create a dictionary called charLastIndex = {}
        # - Iterate through s and per char:
        #   - If char in keys of charLastIndex:
        #     - currentSubStrLen = index of char - charLastIndex[char]
        #   - Else:
        #     - currentSubStrLen += 1
        #   - charLastIndex[char] = index of this char
        #   - longestSubStrLen = max(longestSubStrLen,currentSubStrLen)

        # Tracing:
        # - s = "zxyzabcxz"
        #   - i = 0 -> z:
        #     - currentSubStrLen = 1
        #     - charLastIndex = {z:0}
        #     - longestSubStrLen = 1
        #   - i = 1 -> x:
        #     - currentSubStrLen = 2
        #     - charLastIndex = {z:0,x:1}
        #     - longestSubStrLen = 2
        #   - i = 2 -> y:
        #     - currentSubStrLen = 3
        #     - charLastIndex = {z:0,x:1,y:2}
        #     - longestSubStrLen = 3
        #   - i = 3 -> z:
        #     - currentSubStrLen = 3
        #     - charLastIndex = {z:3,x:1,y:2}
        #     - longestSubStrLen = 3
        #   - i = 4 -> a:
        #     - currentSubStrLen = 4
        #     - charLastIndex = {z:3,x:1,y:2,a:4}
        #     - longestSubStrLen = 4
        #   - i = 5 -> b:
        #     - currentSubStrLen = 5
        #     - charLastIndex = {z:3,x:1,y:2,a:4,b:5}
        #     - longestSubStrLen = 5
        #   - i = 6 -> c:
        #     - currentSubStrLen = 6
        #     - charLastIndex = {z:3,x:1,y:2,a:4,b:5,c:6}
        #     - longestSubStrLen = 6
        #   - i = 7 -> x:
        #     - currentSubStrLen = 6
        #     - charLastIndex = {z:3,x:7,y:2,a:4,b:5,c:6}
        #     - longestSubStrLen = 6
        #   - i = 8 -> z:
        #     - currentSubStrLen = 5
        #     - charLastIndex = {z:3,x:7,y:2,a:4,b:5,c:6}
        #     - longestSubStrLen = 6

        longestSubStrLen = 0
        currentSubStrLen = 0
        charLastIndex = {}
        for index,char in enumerate(s):
            if char in charLastIndex and index - charLastIndex[char] <= currentSubStrLen:
                currentSubStrLen = index - charLastIndex[char]
            else:
                currentSubStrLen += 1
            charLastIndex[char] = index
            longestSubStrLen = max(longestSubStrLen,currentSubStrLen)
        return longestSubStrLen
