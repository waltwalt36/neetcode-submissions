'''
Binary Search
Middle = matrix[(columns // 2)][(rows // 2)]
left, right = 0, 
'''

class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        sub_length = len(matrix[0])
        total_length = len(matrix) * sub_length

        left, right = 0, total_length - 1

        while left <= right:
            midpoint = (right + left) // 2

            x = midpoint // sub_length
            y = midpoint - (sub_length * x)

            if target == matrix[x][y]:
                return True
            elif target < matrix[x][y]:
                right = midpoint - 1
            else:
                left = midpoint + 1
        return False

