def isValid(s):
    
    open = 0
    close = 0
    
    for char in s:
        if char == '(':
            open += 1
        if char == ')':
            close += 1
        if close > open:
            return False
        
    if open == close:
        return True
    
def LongestValidParenthesisSubstring(s):
    
    if len(s) == 0:
        return 0
    
    lengths = []
    
    for i in range(0, len(s)):
        for j in range(i, len(s)):
            sub = s[i : j + 1]
            if isValid(sub):
                lengths.append(len(sub))
                
    lengths.sort(reverse=True)
  
    if len(lengths) == 0:
        return 0
    return lengths[0]
    
string = input("ENTER THE STRING:  ")
out = LongestValidParenthesisSubstring(string)
print(out)
            
