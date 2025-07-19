class Solution:
    def splitArray(self, nums: List[int]) -> int:
        s1=0
        s2=0
        for i in range(len(nums)):
            if i>1:
                prime=True
                for j in range(2,int(i**0.5)+1):
                    if i%j==0:
                        prime=False
                        break
            else:
                prime=False

            if prime:
                s1+=nums[i]
            else:
                s2+=nums[i]
        return abs(s1-s2)
            
            
        