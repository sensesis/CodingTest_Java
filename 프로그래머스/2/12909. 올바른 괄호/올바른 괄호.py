def solution(s):
    answer = True
    sta = []
    
    for ch in s:
        if not sta or ch == "(":
            sta.append(ch)
        else:
            if sta[-1] == "(" and ch == ")":
                sta.pop()      
        
    if sta:
        return False
    
    return True

"""
1. 스택 사용
"""