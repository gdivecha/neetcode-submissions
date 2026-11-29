class Solution:
    def isPalindrome(self, s: str) -> bool:
        # Requirements:
        # - Given string s:
        #   - Return true if palindrome
        #   - Return false otherwise
        # - Palindrome = String that reads the same forward and backward
        #   - Case-insensitive
        #   - Ignores all non-alphanumeric characters:
        #     - Alphanumeric chars = A-Z, a-z 0-9
        
        # Constraints:
        # - 1 <= s.length <= 1000
        # - s is made up of only printable ASCII characters

        # Pseudocode:
        # - leftIndex = 0
        # - rightIndex = s.length - 1
        # - while leftIndex <= rightIndex:
        #   - leftCharacter = s[leftIndex]
        #   - rightCharacter = s[rightIndex]
        #   - If leftCharacter and rightCharacter are both alphanumeric:
        #     - If leftCharacter.lowerCase() == rightCharacter.lowerCase():
        #       - leftIndex++
        #       - rightIndex--
        #     - Otherwise:
        #       - Return false
        #   - Else:
        #     - If leftCharacter is not alphanumeric:
        #       - leftIndex++
        #     - If rightCharacter is not alphanumeric:
        #       - rightIndex--
        # - Return true

        leftIndex = 0
        rightIndex = len(s) - 1

        while (leftIndex <= rightIndex):
            leftCharacter = s[leftIndex]
            rightCharacter = s[rightIndex]
            if (leftCharacter.isalnum() and rightCharacter.isalnum()):
                if leftCharacter.lower() == rightCharacter.lower():
                    leftIndex += 1
                    rightIndex -= 1
                else:
                    return False
            else:
                if not leftCharacter.isalnum():
                    leftIndex += 1
                if not rightCharacter.isalnum():
                    rightIndex -= 1
        
        return True

    




