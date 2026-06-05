class Solution:
    def longestValidParentheses(self, s: str) -> int:
        st=[-1]
        mlen=0
        for i,c in enumerate(s):
            if c=="(":
                st.append(i)
            else:
                st.pop()
                if not st:
                    st.append(i)
                else:
                    mlen=max(mlen,i-st[-1])
        return mlen