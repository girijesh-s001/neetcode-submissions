class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        length = len(nums)
        lst = [1]*length
        p=1
        for i in range(length):
            lst[i]=p
            p*=nums[i]
        s=1
        for i in range(length-1,-1,-1):
            lst[i]*=s
            s*=nums[i]
        return lst