class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:

        result = []

        def backtrack(path, remaining):

            if len(remaining) == 0:
                result.append(path[:])
                return

            for i in range(len(remaining)):
                num = remaining[i]

                path.append(num)

                backtrack(path, remaining[:i] + remaining[i+1:])

                path.pop()

        backtrack([], nums)

        return result