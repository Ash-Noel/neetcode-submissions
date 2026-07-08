class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        flag = True
        
        # check if the input has one word greater length than the other (xx || xxx)
        if (len(s) < len(t) or len(s) > len(t)):
            flag = False
            
        elif (len(s) == len(t)):
            # if the words are the same length, check for unique letters in both words
            wordset = list(set(s + t)) # go through the common unique letters 
            i = 0
            
            # see if the amount of letters in each word matches
            while (i < len(wordset)):
                if (s.count(wordset[i]) != t.count(wordset[i])):
                    flag = False
                i += 1
            
        return flag        