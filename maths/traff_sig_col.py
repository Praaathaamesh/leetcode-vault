class Solution:
    def trafficSignal(self, timer: int) -> str:
        return "Orange" if timer == 30 else "Green" if timer == 0 else "Red" if timer > 30 and timer <= 90 else "Invalid"
