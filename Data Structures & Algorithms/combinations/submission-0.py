class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        ans = []

        def combs(currNum,subset):

            if len(subset) == k:
                ans.append(subset.copy())
                return
            
            if currNum>n:
                return


            subset.append(currNum)
            combs(currNum+1,subset)

            subset.pop()
            combs(currNum+1, subset)
        
        combs(1,[])

        return ans
        

