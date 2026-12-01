class Solution:
    def isValid(self, s: str) -> bool:
        hash_map = {'}':'{',']':'[',')':'('}
        stack = []
        for string in s : 
            if string not in hash_map : 
                stack.append(string)
            elif stack and hash_map[string] == stack[-1] : 
                stack.pop(-1)
            else : 
                return False
        if stack : 
            return False
        else : 
            return True