class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result = []
        path = []

        def dfs(choices):
            if not choices:
                result.append(path.copy())
                return

            for ch in choices.copy():
                path.append(ch)
                choices.remove(ch)
                dfs(choices)
                choices.append(ch)
                path.pop()

        dfs(nums)

        return result
