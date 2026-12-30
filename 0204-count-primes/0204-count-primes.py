# class Solution:
#     def countPrimes(self, num: int) -> int:
#         count=0
#         if num ==1 or num ==0:
#             return 0

#         for n in range (2,num):  # 1 more loop
#             ans=True

#             for i in range (2,int(n**0.5)+1): # previous loop to find prime or not
#                 if n % i ==0:
#                     ans=False
#                     break
#             if ans:
#                 count+=1
#         return count


class Solution:
    def countPrimes(self, n: int) -> int:
        if n <= 2:
            return 0

        prime = [True] * n
        prime[0] = False
        prime[1] = False

        for i in range(2, int(n**0.5) + 1):
            if prime[i]:
                for j in range(i * i, n, i):
                    prime[j] = False

        return sum(prime)
