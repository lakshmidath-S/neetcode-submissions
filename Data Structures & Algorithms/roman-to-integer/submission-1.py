class Solution:
    def romanToInt(self, s: str) -> int:
        priority={'I':1,'V':2,'X':3,'L':4,'C':5,'D':6,'M':7}

        def convert(x,i):
            if i==len(s)-1:
                if x=='I':
                    return 1
                elif x=='V':
                    return 5
                elif x=='X':
                    return 10
                elif x=='L':
                    return 50
                elif x=='C':
                    return 100 
                elif x=='D':
                    return 500
                else:
                    return 1000
            else:
                if priority[s[i]]<priority[s[i+1]]:
                    return (convert(s[i],len(s)-1))*-1
                else:
                    return convert(s[i],len(s)-1)
        a=0
        for i in range(len(s)):
            a+=convert(s[i],i)
        return a
        