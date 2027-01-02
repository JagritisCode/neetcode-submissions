class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        m, n = len(board), len(board[0])
        cur_str = ''
        cur_index = 0
        seen_set  = set ()

        def search(i, j, cur_index):            
            cur_index += 1
            seen_set.add((i, j))    

            if cur_index == len(word):
                return True

            directions = [(i-1, j), (i+1, j), (i, j-1), (i, j+1)]

            for i_new, j_new in directions:
                if i_new >= 0 and i_new < m and j_new >= 0 and j_new < n and board[i_new][j_new] == word[cur_index] and (i_new, j_new) not in seen_set:
                    if search(i_new, j_new, cur_index):
                        return True

            seen_set.remove((i, j))
            return False

        for i in range(m):
            for j in range(n):
                if board[i][j] == word[0]:
                    if search(i, j, cur_index):
                        return True
                    
        return False