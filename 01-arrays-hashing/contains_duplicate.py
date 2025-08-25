from typing import List  # import hashset
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # create a empty hash set
        hashset = set()
        for n in nums: # list all nums out
            if n in hashset: # if the n in hashset already, we return true 
                return True
            hashset.add(n) # otherwise we add n into hashset
        return False # if not find dulicate, wer trurn false
    
# create a main for test result
if __name__ == "__main__": # public static void main(String[] args)
    solution = Solution() 
    # create test case
    test1=[1,2,4,1] # it shold return true
    test2=[1,2,3,4] # it should return false
    print(solution.hasDuplicate(test1)) # expect true 
    print(solution.hasDuplicate(test2)) # expect false




'''
Contains Duplicate
Given an integer array nums, return true if any value appears more than once in the array, otherwise return false.
Example 1:
Input: nums = [1, 2, 3, 3]
Output: true

Logic: 
1, input and output
input: an integer nums list with some nums duplicate
output: boolean return true if at least one duplicate,otherwise return false 
2, three way to solve it with time complexity
a. bruce: use each element to chech next to end elements to compare and repeat it until find
one duplicate stop to return true or false.
time O(n^2), space is O(1)(no need to extra memory)
b.sorting: sorting it first then use i and j to check each pair for once.
time: O(nlogn), space: O(1)
c. hashset: we make new empty space and add element inside and check if inside 
have same element, we return true. 
time: O(n) and space: O(n)
'''