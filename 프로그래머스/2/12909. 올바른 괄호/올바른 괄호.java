import java.util.*;

class Solution {
    boolean solution(String s) {
        boolean answer = true;
        Deque<Character> sta = new ArrayDeque<>();
        
        for (char ch : s.toCharArray()) {
            if (ch == '(') {
                sta.push(ch);
            }
            else {
                if (sta.isEmpty()) {
                    return false;
                }
                sta.pop();
            }
        }

        return sta.isEmpty();
    }
}