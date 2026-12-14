def solution(dirs):
    answer = 0
    x, y = 0, 0
    s = set()
    
    for cur in dirs:
        px, py = x, y

        if cur == 'U':
            if y != 5:
                y += 1

        elif cur == 'D':
            if y != -5:
                y -= 1

        elif cur == 'R':
            if x != 5:
                x += 1
        else:
            if x != -5:
                x -= 1
        
        if px == x and py == y:
            continue
            
        s.add((x, y, px, py))
        s.add((px, py, x, y))

    return len(s) // 2




"""
1. set 사용해서 해당 카운트 세기
2. 0.0 좌표계 기준으로, for로 문자 하나씩 받음. 숫자 더한 값을 set에 넣음.


필요 변수:
1. 정답 = answer
2. 현재위치 = cur
3. set = s
질문. set도 이차원 배열이 가능한지?
"""