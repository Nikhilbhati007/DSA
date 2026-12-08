class Solution:
    def multiply(self, num1, num2):

        if num1 == "0" or num2 == "0":
            return "0"

        n = len(num1)
        m = len(num2)

        res = [0] * (n + m)

        for i in range(n - 1, -1, -1):
            for j in range(m - 1, -1, -1):

                mul = int(num1[i]) * int(num2[j])

                total = mul + res[i + j + 1]

                res[i + j + 1] = total % 10
                res[i + j] += total // 10

        return ''.join(map(str, res)).lstrip('0')