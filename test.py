def maxArea(height):
    left, right = 0, len(height) - 1
    maxArea = 0

    while left < right:
        h = min(height[left], height[right])
        width = right - left
        area = h * width

        maxArea = max(maxArea, area)

        if height[left] < height[right]:
            left += 1
        else:
            right -= 1

    return maxArea

height = [1,7,2,5,4,7,3,6]
print(maxArea(height))