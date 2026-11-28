class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        ans = []

        def pars(nOpen, nClosed, string):
            if len(string) == 2 * n:
                ans.append(string)
                return

            if nOpen < n:
                pars(nOpen + 1, nClosed, string + "(")
            if nClosed < nOpen:
                pars(nOpen, nClosed + 1, string + ")")

        pars(0, 0, "")
        return ans