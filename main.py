def isValid(s):
    
    opening = 0
    closing = 0
    
    for char in s:
        if char == '(':
            opening += 1
        if char == ')':
            closing += 1
        if closing > opening:
            return False
        
    if opening == closing:
        return True
    
def LongestValidParenthesisSubstring(s):
    
    if len(s) == 0:
        return 0
    
    max_length = 0
    
    for i in range(0, len(s)):
        for j in range(i, len(s)):
            sub = s[i : j + 1]
            if isValid(sub):
                max_length = max(max_length, len(sub))
                
    return max_length
    
string = input("ENTER THE STRING:  ")
out = LongestValidParenthesisSubstring(string)
print(out)
            
