class Solution:
    def generateParenthesis(self, n: int) -> list[str]:

        res = []

        def genPar(open_par, close_par, par):

            if open_par == 0 and close_par == 0:
                res.append(par)
                return

            if open_par > 0:
                genPar(open_par - 1, close_par, par + '(')

            if close_par > open_par:
                genPar(open_par, close_par - 1, par + ')')

        genPar(n, n, '')
        return res