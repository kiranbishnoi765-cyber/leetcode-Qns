class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        hashmap={}
        for i in range(0,len(nums)):
            
            if nums[i] not in hashmap:

                hashmap[nums[i]]=[i]
            else:
                hashmap[nums[i]].append(i)
        nums.sort()
        left=0
        right=len(nums)-1
        while left<right:
            sum= nums[left]+nums[right]
            if sum==target:
                if nums[left]==nums[right]:
                    return [hashmap[nums[left]][0],hashmap[nums[left]][1]]
                return [hashmap[nums[left]][0],hashmap[nums[right]][0]]
            if sum>target:
                right-=1
            else:
                left+=1
        return [-1,-1]


        
        