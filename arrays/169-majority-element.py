''' 
Given an array nums of size n, return the majority element.

The majority element is the element that appears more than ⌊n / 2⌋ times. You may assume that the majority element always exists in the array.

 

Example 1:

Input: nums = [3,2,3]
Output: 3
Example 2:

Input: nums = [2,2,1,1,1,2,2]
Output: 2

'''
class Solution(object):
    def majorityElement(self, nums):
        freq = 0
        ans = 0
        for i in range(len(nums)):
            if freq==0:
                ans = nums[i]
            if ans==nums[i]:
                freq +=1
            else:
                freq-=1
        count = 0
        for val in nums:
            if ans==val:
                count+=1
        if count>len(nums)//2:
            return ans
        else:
            return -1