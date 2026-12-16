class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        dictCloseToOpen = { ")" : "(", "]" : "[", "}" : "{" }

        for c in s:
            if c in dictCloseToOpen:
                if stack and stack[-1] == dictCloseToOpen[c]:
                                #stack[-1] refers to top of stack
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)
        
        return True if not stack else False