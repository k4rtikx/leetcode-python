class Solution:
    def distinctPrimeFactors(self, nums: list[int]) -> int:
        sett = set()
        for num in nums:
            for i in range(2, int(num**0.5) + 1):
                if num % i == 0:
                    while num % i == 0:
                        sett.add(i)
                        num //= i

            if num > 1:
                sett.add(num)

        return len(sett)