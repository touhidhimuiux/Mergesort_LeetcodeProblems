class Solution:
    def merge(self, num1, m, num2, n):
        s1 = m - 1
        s2 = n - 1
        i = m + n - 1

        while s2 >= 0:
            if s1 < 0 or num1[s1] <= num2[s2]:
                num1[i] = num2[s2]
                s2 -= 1
            else:
                num1[i] = num1[s1]
                s1 -= 1
            i -= 1

# Test
num1 = [1, 2, 3, 0, 0, 0]
num2 = [2, 5, 6]
Solution().merge(num1, 3, num2, 3)
print(num1)
