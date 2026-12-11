class Solution:
    def findBuildings(self, heights: List[int]) -> List[int]:
        currmax=heights[-1]
        view=[]
        i=len(heights)-1
        view.append(i)
        for i in range(len(heights)-1,-1,-1):
            if heights[i]>currmax:
                view.append(i)
                currmax=heights[i]
        return sorted(view)