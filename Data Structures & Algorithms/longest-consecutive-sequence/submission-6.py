class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        #common basic condition
        if not nums:
            return 0

        nums = set(nums)
        hi = 0
        for num in nums:
            if num-1 not in nums:
                l = 1
                while num+l in nums:
                    l+=1
                if l > hi:
                    hi = l
        return hi
        '''nums = sorted(set(nums))
        print(nums)
        count = 1
        max_val = count
        for i in range(0, len(nums)-1):
            j = i+1
            if nums[j] - nums[i] == 1:
                count += 1
                if max_val <= count :
                    max_val = count
            else:
                count = 1
        return max_val'''