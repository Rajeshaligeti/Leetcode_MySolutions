class Solution {
    public String makeFancyString(String s) {
        StringBuilder ans= new StringBuilder();
        int cnt=0;
        for (int i=0;i<s.length();i++){
            if(i>0 && s.charAt(i)==s.charAt(i-1)){
                cnt++;
            }
            else{
                cnt=1;
            }
            if (cnt<3){
                ans.append(s.charAt(i));
            }


        }
        return ans.toString();
    }
}