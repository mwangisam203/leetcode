def trap(height):
    if not height: return 0

    l, r = 0, len(height) - 1
    leftMax, rightMax = height[l], height[r]
    water = 0
    
    while l < r:
        
        if leftMax < rightMax:
            l += 1
            leftMax = max(leftMax, height[l])
            water += leftMax - height[l]
            
        else:
            r -= 1
            rightMax = max(rightMax, height[r])
            water += rightMax - height[r]

    return water


print(trap([4, 2, 0, 3, 2, 5]))
           



