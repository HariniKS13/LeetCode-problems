class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        nums=0
        for i in digits:
            nums=nums*10+i
        nums+=1
        result=[]
        for i in str(nums):
            result.append(int(i))
        return result
