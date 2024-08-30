class Solution {
    public int maxScore(String s) {
        int cnt=0;
        for(int i=1;i<s.length();i++){
            String left=s.substring(0,i);
            String right=s.substring(i,s.length());
            int cnt0=0;
            int cnt1=0;
            for(char c:left.toCharArray()){
                if(c=='0'){
                    cnt0++;
                }
            }
            for(char c: right.toCharArray()){
                if(c=='1'){
                    cnt1++;
                }
            }
            int score=cnt0+cnt1;
            cnt=Math.max(cnt,score);
        }
        return cnt;

        
    }
}