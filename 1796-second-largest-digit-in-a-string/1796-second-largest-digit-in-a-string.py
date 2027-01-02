class Solution:
    def secondHighest(self, s: str) -> int:
        a=[]
        for ch in s:
            if ch in '1234567890' and int(ch) not in a:
                a.append(int(ch))
        a.sort()
        if len(a)<=1:
            return -1
        return a[-2]