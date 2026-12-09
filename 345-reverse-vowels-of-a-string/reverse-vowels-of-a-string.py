class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels = "aeiouAEIOU"
        r = list(s)
        i = 0
        j = len(r)-1
        while i<j:
            if r[i] in vowels and r[j] in vowels:
                r[i], r[j] = r[j],r[i]
                i+=1
                j-=1
            elif r[i] not in vowels:
                i+=1
            else:
                j-=1
        return "".join(r)
           

        