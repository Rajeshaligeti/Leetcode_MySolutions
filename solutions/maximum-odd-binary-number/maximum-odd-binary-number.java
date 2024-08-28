class Solution {
    public String maximumOddBinaryNumber(String s) {
        int cnt=0,cnt1=0;
        for(char a: s.toCharArray()){
            if(a=='0') cnt++;
            else if(a=='1') cnt1++;

        }

        StringBuilder ans=new StringBuilder();
        ans.append("1".repeat(cnt1-1));
        ans.append("0".repeat(cnt));
        ans.append("1");
        return ans.toString();
    }
}