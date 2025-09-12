class Solution {
    public boolean canPartition(int[] nums) {
        int tot=0;
        for(int i:nums){
            tot+=i;
        }
        if(tot%2!=0){
            return false;
        }
        int target=tot/2;
        Set<Integer>dp=new HashSet<>();
        dp.add(0);
        for(int i:nums){
            Set<Integer>dp2=new HashSet<>(dp);
            for(int j:dp){
                int sum=j+i;
                if (sum==target){
                    return true;
                }
                dp2.add(sum);
            }
            dp=dp2;  
        }
        return dp.contains(target);


    }
}