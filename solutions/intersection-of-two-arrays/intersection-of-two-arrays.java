class Solution {
    public int[] intersection(int[] nums1, int[] nums2) {
        Set<Integer>l1=new HashSet<>();
        for (int i=0;i<nums1.length;i++){
            for(int j=0;j<nums2.length;j++){
                if (nums1[i]==nums2[j]){
                    l1.add(nums1[i]);
                }
            }
        }
        int[] arr=new int[l1.size()];
        int index=0;
        for(int i: l1 ){
            arr[index++]=i;
        }
        return arr;

    }
}