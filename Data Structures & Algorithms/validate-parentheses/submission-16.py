class Solution:
    def isValid(self, s: str) -> bool:
        # Expectations:
        # - Requirements:
        #   - Given a string s with '(', ')', '{', '}', '[', ']'
        #   - Valid:
        #     - Open closed by same type of closed bracket -> '(' close by ')'
        #     - Open closed in correct order -> '({)}' can't be valid
        #     - Closed bracket cannot come before its corresponding opn -> ')(' not valid
        #   - Return if valid or not
        
        # Pseudocode:
        # - Create a dict called bracketMap = {}
        #   - Key = An Open bracket character
        #   - Value = Closed bracket character corresponding to that open bracket
        # - Create a stack = []
        # - Iterate through s:
        #   - If character is a key within bracketMap (It's an open bracket):
        #     - Find bracketMap[character] and push it to the stack
        #   - Otherwise if it is not an open bracket:
        #     - If stack is empty:
        #       - Return false
        #     - Otherwise:
        #       - poppedBracket = stack.pop()
        #       - If poppedBracket is not the same as character:
        #         - Return false
        # - If stack is empty:
        #   - Return true
        # - Otherwise:
        #   - Return false

        bracketMap = {
            '(':')',
            '{':'}',
            '[':']'
        }
        stack = []

        for bracket in s:
            if bracket in bracketMap:
                stack.append(bracketMap.get(bracket))
            else:
                if len(stack) == 0:
                    return False
                else:
                    poppedBracket = stack.pop()
                    if poppedBracket != bracket:
                        return False
        
        if len(stack) == 0:
            return True
        return False
