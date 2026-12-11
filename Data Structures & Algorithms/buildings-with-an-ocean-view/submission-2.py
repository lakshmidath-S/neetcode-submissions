class Solution:
    def findBuildings(self, heights: List[int]) -> List[int]:
        currmax=0
        view=[]
        for i in range(len(heights)-1,-1,-1):
            if heights[i]>currmax:
                view.append(i)
                currmax=heights[i]
        return view[::-1]