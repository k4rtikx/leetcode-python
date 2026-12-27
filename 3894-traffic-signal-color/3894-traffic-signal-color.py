class Solution:
    def trafficSignal(self, timer: int) -> str:
        ans="Invalid"
        if timer == 0 :
            ans = "Green"
        elif timer == 30 :
            ans= "Orange"
        elif 30 < timer  and timer <=90:
            ans= "Red"
        return ans