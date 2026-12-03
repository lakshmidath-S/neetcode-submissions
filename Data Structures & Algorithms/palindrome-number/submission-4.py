class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x<0:
            return False
        a=x
        count=0
        while a:
            count+=1
            a=a//10
        arr=0
        for i in range(count//2):
            arr=(arr*10)+(x%10)
            x=x//10
        if count%2==1:
            x=x//10
        if x==arr:
            return True
        return False