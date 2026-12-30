class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        ans = []
        used = set()
        n=len(digits)

        if digits == "":
            return []
        
        nums = {
            '2': ['a','b','c'],
            '3': ['d','e','f'],
            '4': ['g','h','i'],
            '5': ['j','k','l'],
            '6': ['m','n','o'],
            '7': ['p','q','r','s'],
            '8': ['t','u','v'],
            '9': ['w','x','y','z'],
        }

        def dfs(curr,index):
            if len(curr) == n:
                ans.append(curr)
                return

            letters = nums[digits[index]]

            for i in letters:
                curr=curr+i
                dfs(curr,index+1)
                curr = curr[:-1]
        
        dfs("",0)
        return ans






            