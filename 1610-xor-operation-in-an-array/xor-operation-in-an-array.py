
class Solution:
    def xorOperation(self, n, start):
        result = 0

        for i in range(n):
            nums = start + 2 * i
            result = result ^ nums

        return result
