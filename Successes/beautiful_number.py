"""
2048. Next Greater Numerically Balanced Number
(Difficulty: Medium)
An integer x is numerically balanced if for every digit d in the number x, there are exactly d occurrences of that digit in x.
Given an integer n, return the smallest numerically balanced number strictly greater than n.
"""


class Solution:
    def nextBeautifulNumber(self, n: int) -> int:
        """Time: ~1.5 hours"""
        # 0 <= n <= 10^6
        # find len(number) convert to string
        # find frequency of each possible digit in the string
        if n == 0:
            return 1
        n_str = str(n)
        len_n = len(n_str)
        if len_n == 1:
            return 22
        list_digits = [i for i in range(1, 10)]
        n_first_d = int(n_str[0])
        for i in range(n + 1, n_first_d * (10**len_n)):
            i_str = str(i)
            if len(i_str) >= int(
                i_str[0]
            ):  # if first digit of i is less than its number of digits
                if "0" not in i_str:
                    is_beaut = True
                    for d in list_digits:
                        if str(d) in i_str:
                            freq_d = self.get_freq(str(d), i_str)
                            if d != freq_d:
                                is_beaut = False
                    if is_beaut:
                        return i

    def get_freq(self, char: str, string: str) -> int:
        freq = 0
        for c in string:
            if c == char:
                freq += 1
        return freq
