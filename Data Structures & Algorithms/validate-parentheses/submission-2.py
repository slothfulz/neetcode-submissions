class Solution:
    def isValid(self, s: str) -> bool:
        '''
        1. create hashmap mapping every closed bracket to open bracket
        2. iterate through s
        3. check if the last thing on the stack matches the value of the ky on the hashmap (if stack and stack[-1] == hashmap[c]:)
        4. pop the last character in the stack
        5. if it doesnt match the opening in the hashmap return false
        5a. if the stack is empty by the end return true
        6. if it is not an closed bracket add the thing to the stack
        
        '''

        closeopen  = {"]": "[",  "}" : "{", ")": "(" }
        stack = []
        for i in s:
            if i in closeopen:
                if stack and stack[-1] == closeopen[i]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(i)
        if len(stack) == 0:
            return True
        else:
            return False
        
        