def twoSumx(nums, target):
    L, R = 0, len(nums) - 1

    while L < R:
        curSum = nums[L] + nums[R]

        if curSum < target:
            L += 1
        elif curSum > target:
            R -= 1
        else:
            return [L+1, R + 1]

    return[]
        
  
