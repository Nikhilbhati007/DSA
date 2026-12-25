class Solution:
    def flipLights(self, n, presses):

        n = min(n, 6)
        presses = min(presses, 4)

        res = set()

        def solve(state, p):

            if p == 0:
                res.add(tuple(state))
                return

            # Button 1
            s1 = [1 - x for x in state]
            solve(s1, p - 1)

            # Button 2
            s2 = state[:]
            for i in range(1, n, 2):
                s2[i] ^= 1
            solve(s2, p - 1)

            # Button 3
            s3 = state[:]
            for i in range(0, n, 2):
                s3[i] ^= 1
            solve(s3, p - 1)

            # Button 4
            s4 = state[:]
            for i in range(0, n, 3):
                s4[i] ^= 1
            solve(s4, p - 1)

        solve([1] * n, presses)

        return len(res)