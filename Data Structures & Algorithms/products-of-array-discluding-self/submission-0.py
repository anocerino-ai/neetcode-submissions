class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prod  = 1
        count_zero = 0
        for num in nums:
            if num != 0:
                prod *=num
            else:
                count_zero +=1
        if count_zero > 1:
            return [0]*len(nums)
        
        res = []
        for num in nums:
            if num != 0:
                if count_zero > 0 :
                    res.append(0)
                else:
                    res.append(prod//num)
            else:
                res.append(prod)
        
        return res