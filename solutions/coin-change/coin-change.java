class Solution {
    public int coinChange(int[] coins, int amount) {
        int[] dp=new int[amount+1];
        Arrays.fill(dp,Integer.MAX_VALUE);
        dp[0]=0;
        Arrays.sort(coins);
        for(int i=0;i<=amount;i++){
            for (int j: coins){
                if ((i-j)<0){
                    break;
                }
                else if(dp[i-j]!=Integer.MAX_VALUE){
                    dp[i]=Math.min(dp[i],dp[i-j]+1);
                }
            }

        }
        return (dp[amount]==Integer.MAX_VALUE)?-1:dp[amount];

    }
}