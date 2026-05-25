class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        words=s.split()
        return len(pattern)==len(words) and len(set(zip(words,pattern)))==len(set(words))==len(set(pattern))