class Solution:
    def isPalindrome(self, s: str) -> bool:
        text = ""
        for ch in s:
            if ch.isalnum():
                text+=ch.lower()
        n = len(text)
        j = n -1 
        for i in range(n//2):
            if(text[i]!=text[j]):
                return False
            else:
                j = j -1 
        return True
            

        
        