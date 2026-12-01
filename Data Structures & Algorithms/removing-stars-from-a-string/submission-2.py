class Solution:
    def removeStars(self, s: str) -> str:
        stack=[]
        top=0
        for i in range(len(s)):
            if s[i]!='*':
                    stack.append(s[i])
            elif s[i]=='*':
                if stack:
                    stack.pop()
        return ''.join(stack)

