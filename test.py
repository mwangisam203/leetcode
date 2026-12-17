def maxArea(height):
    l, r = 0, len(height) - 1
    maxArea = 0

    while l < r:
        h = min(height[l], height[r]) 
        width = r - l

        area = h * width
        maxArea = max(maxArea, area)

        if height[l] < height[r]:
            l += 1

        else:
            r -= 1

    return maxArea

print(maxArea([1,7,2,5,4,7,3,6]))