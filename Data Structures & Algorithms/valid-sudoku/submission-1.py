from collections import Counter

class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        n = len(board)
        # scan horizontally
        for i in range(n):
            mp = Counter(board[i])
            for key, value in mp.items():
                if key != "." and value > 1:
                    return False


        # scan vertically
        for i in range(n):
            mp = {}
            for j in range(n):
                mp[board[j][i]] = 1 if board[j][i] not in mp else mp[board[j][i]] + 1
                if board[j][i] != "." and mp[board[j][i]] > 1:
                    return False


        # scan quadrant
        sectors = [0,3,6]
        for i in sectors:
            for j in sectors:
                mp = {}
                for u in range(i, i +3):
                    for v in range(j, j +3):
                        mp[board[u][v]] = 1 if board[u][v] not in mp else mp[board[u][v]] + 1
                        if board[u][v] != "." and mp[board[u][v]] > 1:
                            return False


        return True

