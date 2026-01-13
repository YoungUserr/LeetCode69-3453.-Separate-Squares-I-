class Solution:
    def separateSquares(self, squares):
        y_coords = set()
        for x, y, l in squares:
            y_coords.add(y)
            y_coords.add(y + l)
        
        y_coords = sorted(y_coords)
        
        total_area = sum(l * l for _, _, l in squares)
        half_area = total_area / 2.0
        
        for i in range(len(y_coords) - 1):
            y_low = y_coords[i]
            y_high = y_coords[i + 1]
            
            area_below_low = self.getAreaBelow(squares, y_low)
            area_below_high = self.getAreaBelow(squares, y_high)
            
            if area_below_low <= half_area <= area_below_high:
                if area_below_high != area_below_low:
                    ratio = (half_area - area_below_low) / (area_below_high - area_below_low)
                    result = y_low + ratio * (y_high - y_low)
                    return result
                else:
                    return y_low
        
        return (y_coords[0] + y_coords[-1]) / 2.0
    
    def getAreaBelow(self, squares, y_line):
        area = 0.0
        for x, y, l in squares:
            if y + l <= y_line:
                area += l * l
            elif y < y_line:
                overlap = y_line - y
                area += l * overlap
        return area