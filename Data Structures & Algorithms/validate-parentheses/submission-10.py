class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2 != 0:
            return False
        
        pending_top = []
        stack = []
        print(s)
        for i in s:
            if i in ["(", "[", "{"]:
                stack.append(i)
            elif stack and stack[-1] + i in ["{}", "()", "[]"]:
                stack.pop()
            else:
                pending_top.append(i)
            print("Stack:", stack, "pending_top", pending_top)
            
        return True if stack == [] and pending_top == [] else False