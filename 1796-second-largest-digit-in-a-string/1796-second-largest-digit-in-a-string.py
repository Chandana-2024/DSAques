class Solution:
    def secondHighest(self, s: str) -> int:
        lg = -1
        st = -1

        for ch in s:
            if ch.isdigit():
                num = int(ch)

                if num > lg:
                    st = lg
                    lg = num
                elif num < lg and num > st:
                    st = num
        return st



        