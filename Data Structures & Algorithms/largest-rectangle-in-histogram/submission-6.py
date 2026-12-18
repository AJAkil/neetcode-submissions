class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        s  = [ ]
        area = 0
        heights.append(0)


        for i, x in enumerate(heights):
            while s and heights[s[-1]] > x:
                popped_height = heights[s.pop()]
                #print(popped_height)
                if s:
                    w = i - s[-1] - 1 # after the popping is done 
                else:
                    w = i # why? cause when we p[op off everything and stck is empty, the entire width upto the start of the array becomes i

                area = max(area, w * popped_height) # handles the case of both forward larger rectangtles and implcit case of backward rectangles that were behind the s[-1] but were larger in size so they have ot be in the width calculation as well
            # else we just add that to the stack
            s.append(i)
            #print(s)
        return area
