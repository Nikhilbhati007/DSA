class Solution(object):
    def minLights(self, lights):
        n = len(lights)

        diff = [0] * (n + 2)

        # Mark existing bulb coverage
        for i in range(n):
            if lights[i] > 0:
                left = max(0, i - lights[i])
                right = min(n - 1, i + lights[i])

                diff[left] += 1
                diff[right + 1] -= 1

        ans = 0
        covered = 0

        for i in range(n):
            covered += diff[i]

            if covered == 0:
                ans += 1

                # Install bulb at i + 1 (or i at boundary)
                right = min(n - 1, i + 2)

                covered += 1
                diff[right + 1] -= 1

        return ans