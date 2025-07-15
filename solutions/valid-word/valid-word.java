class Solution {
    public boolean isValid(String word) {
        if (word.length()<3){
            return false;
        }
        int vow = 0, con = 0;
        String v = "aeiouAEOIOU";
        for(char i: word.toCharArray()){
            if (Character.isLetter(i)){
                if (v.indexOf(i)!=-1){
                    vow++;
                }
                else{
                    con++;
                }
            }
            else if (!Character.isDigit(i)){
                return false;
            }
        }
            return vow>=1 && con>=1;
        
    }
}