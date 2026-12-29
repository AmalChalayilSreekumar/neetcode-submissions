class Trie:
    def __init__(self):
        self.letters = [None]*26
        self.isWordEnd = False

    def insert(self, word):
        if not word:
            self.isWordEnd = True
            return

        char = ord(word[0])-ord('a')

        if not self.letters[char]:
            self.letters[char] = Trie()

        self.letters[char].insert(word[1:])


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        tree = Trie()
        ans = set()
        n = len(board)
        m = len(board[0])

        for word in words:
            tree.insert(word)

        def dfs(tree, currWord, curr, seen):
            x, y = curr

            if tree.isWordEnd:
                ans.add(currWord)

            if x+1 < n and (x+1,y) not in seen and tree.letters[ord(board[x+1][y])-ord('a')]:
                seen.add((x+1,y))
                dfs(tree.letters[ord(board[x+1][y])-ord('a')], currWord+board[x+1][y], (x+1,y), seen)
                seen.remove((x+1,y))

            if y+1 < m and (x,y+1) not in seen and tree.letters[ord(board[x][y+1])-ord('a')]:
                seen.add((x,y+1))
                dfs(tree.letters[ord(board[x][y+1])-ord('a')], currWord+board[x][y+1], (x,y+1), seen)
                seen.remove((x,y+1))

            if x-1 >= 0 and (x-1,y) not in seen and tree.letters[ord(board[x-1][y])-ord('a')]:
                seen.add((x-1,y))
                dfs(tree.letters[ord(board[x-1][y])-ord('a')], currWord+board[x-1][y], (x-1,y), seen)
                seen.remove((x-1,y))

            if y-1 >= 0 and (x,y-1) not in seen and tree.letters[ord(board[x][y-1])-ord('a')]:
                seen.add((x,y-1))
                dfs(tree.letters[ord(board[x][y-1])-ord('a')], currWord+board[x][y-1], (x,y-1), seen)
                seen.remove((x,y-1))

        for i in range(n):
            for j in range(m):
                char = ord(board[i][j])-ord('a')
                if tree.letters[char]:
                    dfs(tree.letters[char], board[i][j], (i,j), {(i,j)})

        return list(ans)