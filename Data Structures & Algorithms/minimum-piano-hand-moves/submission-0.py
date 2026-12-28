class Solution:
    def minMoves(self, notes: List[int]) -> int:
        ans=0
        i=0
        while i<len(notes):
            minv=notes[i]
            maxv=notes[i]
            j=0
            while j<5:
                if i+j>=len(notes):
                    return ans
                newmin=min(minv,notes[i+j])
                newmax=max(maxv,notes[i+j])
                if newmax-newmin>4:
                    ans+=1
                    break
                minv=newmin
                maxv=newmax
                j+=1
            i+=j
        return ans
