class Solution {
    public int longestPalindrome(String s) {
        HashSet<Character>hs=new HashSet<Character>();
        int cnt=0;
        for(int i=0;i<s.length();i++){
            if(hs.contains(s.charAt(i))){
                hs.remove(s.charAt(i));
                cnt++;
            }
            else{
                hs.add(s.charAt(i));
            }
            
        }
        if(hs.size()!=0){
            return 2*cnt+1;
        }
        else{
            return 2*cnt;
        }
    }
}