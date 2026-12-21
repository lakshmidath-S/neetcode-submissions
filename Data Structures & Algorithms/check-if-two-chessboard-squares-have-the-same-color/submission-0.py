class Solution:
    def checkTwoChessboards(self, coordinate1: str, coordinate2: str) -> bool:
        odd=['a','c','e','g']
        even=['b','d','f','h']
        a,b=coordinate1[0],coordinate2[0]
        i,j=int(coordinate1[1]),int(coordinate2[1])
        if a in odd and b in odd:
            if i%2==j%2:
                return True
            else:
                return False
        if a in even and b in even:
            if i%2==j%2:
                return True
            else:
                return False
        if a in even or b in even:
            if i%2!=j%2:
                return True
            else:
                return False
        

        