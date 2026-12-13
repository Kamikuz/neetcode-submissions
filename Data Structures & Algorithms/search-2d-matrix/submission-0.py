class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # n
        N, M = len(matrix), len(matrix[0])

        top, bot = 0, N - 1

        while top <= bot:
            row = (top+bot)//2

            if target > matrix[row][-1]:
                top = row + 1
            elif target < matrix[row][0]:
                bot = row - 1
            else:
                break

        if top > bot:
            return False
        
        row = matrix[(top+bot) // 2]

        l, r = 0, M - 1

        while l <= r:
            mid = (l + r) // 2
            if row[mid] == target:
                return True
            elif target < row[mid]:
                r = mid - 1
            else:
                l = mid + 1
        
        return False
