class Solution {
    public String firstPalindrome(String[] words) {
        for( String s: words){
            StringBuilder a=new StringBuilder(s).reverse();
            if(s.equals(a.toString())){
                return s;
            }
        }
        return "";
    }
}