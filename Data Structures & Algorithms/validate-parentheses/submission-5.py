class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2 == 1:
            return False
        open = { "(" : ")", "{" : "}", "[" : "}" }
        close = { ")" : "(", "}" : "{", "]" : "[" }
        stack = []
        for i in s:
            stack.append(i)
            if stack[-1] in close:
                print(stack)
                if len(stack) > 1 and close[stack[-1]] == stack[-2]:
                    stack.pop()
                    stack.pop()
                else:
                    return False
        return len(stack) == 0