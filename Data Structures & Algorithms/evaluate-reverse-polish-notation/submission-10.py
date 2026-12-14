class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operations = set(['+', '-', '*', '/'])
        operations_stack = []
        numbers_stack = []
        
        for i in tokens:
            if i in operations:
                n1 = numbers_stack.pop()
                n2 = numbers_stack.pop()
                # print(f"{n2} {i} {n1}")
                if i == '+':
                    numbers_stack.append(n2 + n1)
                elif i == '-':
                    numbers_stack.append(n2 - n1)
                elif i == '*':
                    numbers_stack.append(n2 * n1)
                else:
                    numbers_stack.append(int(n2 / n1))
            else:
                numbers_stack.append(int(i))
            
            
        return numbers_stack.pop()