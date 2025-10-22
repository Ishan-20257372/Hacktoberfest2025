class Solution:
def findLHS(self, nums):
nums.sort()
1=0
maxLength = 0

for i in range(len(nums)):
while nums[i]nums[j] > 1:
if nums [i] nums[j] == 1:
maxLength = max(maxLength, i-j+1)
return maxLength
