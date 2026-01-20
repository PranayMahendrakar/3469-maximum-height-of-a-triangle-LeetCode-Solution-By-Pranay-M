class Solution:
    def maxHeightOfTriangle(self, red: int, blue: int) -> int:
        def calc_height(first, second):
            height = 0
            row = 1
            while True:
                if row % 2 == 1:
                    if first >= row:
                        first -= row
                        height += 1
                    else:
                        break
                else:
                    if second >= row:
                        second -= row
                        height += 1
                    else:
                        break
                row += 1
            return height
        return max(calc_height(red, blue), calc_height(blue, red))