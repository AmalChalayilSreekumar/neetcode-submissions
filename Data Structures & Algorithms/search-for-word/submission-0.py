class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        n = len(word)

        wordStarts = []
        firstLet = word[0]

        xDim = len(board)
        yDim = len(board[0])

        for i in range(0, xDim):
            for j in range(0,yDim):
                if board[i][j] == firstLet:
                    wordStarts.append((i,j))

        if len(wordStarts) == 0:
            return False
        
        def back(ind, trackArr, curr):
            if ind == n:
                return True
            

            letter = word[ind]

            x,y = curr

            if x>0 and (x-1,y) not in trackArr and board[x-1][y] == letter:
                trackArr.add((x-1,y))
                if back(ind+1, trackArr, (x-1,y)):
                    return True
                trackArr.remove((x-1,y))

            if y>0 and (x,y-1) not in trackArr and board[x][y-1] == letter:
                trackArr.add((x,y-1))
                if back(ind+1, trackArr, (x,y-1)):
                    return True
                trackArr.remove((x,y-1))

            if x<xDim-1 and (x+1,y) not in trackArr and board[x+1][y] == letter:
                trackArr.add((x+1,y))
                if back(ind+1, trackArr, (x+1,y)):
                    return True
                trackArr.remove((x+1,y))
                

            if y<yDim-1 and (x,y+1) not in trackArr and board[x][y+1] == letter: 
                trackArr.add((x,y+1))
                if back(ind+1, trackArr, (x,y+1)):
                    return True
                trackArr.remove((x,y+1))
            
            return False
        
        for i in wordStarts:
            X = back(1,{i},i)
            if X:
                return True

        return False

            

            
            
            
