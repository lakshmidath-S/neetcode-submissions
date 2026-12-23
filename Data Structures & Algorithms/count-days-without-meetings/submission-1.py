class Solution:
    def countDays(self, days: int, meetings: List[List[int]]) -> int:
        meetings.sort()
        busy=0
        end=0
        for start,finish in meetings:
            if start>end:
                busy+=finish-start+1
            elif end<finish:
                busy+=finish-end
            end=max(finish,end)
        return days-busy

