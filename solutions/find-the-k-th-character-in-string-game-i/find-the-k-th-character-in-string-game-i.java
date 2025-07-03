class Solution {
    public char kthCharacter(int k) {
        StringBuilder sc =new StringBuilder("a");
        while (sc.length()<k){
            int len=sc.length();
            for(int i=0;i<len;i++){
                sc.append((char)('a'+((sc.charAt(i)-'a')+1)%26));
            }
        }
        return sc.charAt(k-1);
    }
}