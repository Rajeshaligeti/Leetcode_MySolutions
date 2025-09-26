class Solution {
    public int triangleNumber(int[] nums) {
        int cnt=0;
        int n=nums.length;
        Arrays.sort(nums);
        for(int k=n-1;k>=1;k--){
            int i=0,j=(k-1);
            while(i<j){
                if(nums[i]+nums[j]>nums[k]){
                    cnt+=(j-i);
                    j--;
                }
                else{
                    i++;
                }
            }

        }
        return cnt;
    }
}