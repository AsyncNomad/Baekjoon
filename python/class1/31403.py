import sys
a = sys.stdin.readline().strip()    # input() 여러 번 사용하면 timeout 발생 가능, readline 사용
b = sys.stdin.readline().strip()    # 하지만 readline()은 줄 단위로 입력을 받아 \n까지 입력에 포함하므로 strip()을 사용한다.
c = sys.stdin.readline().strip()    # strip()은 문자열 맨 앞과 끝의 공백 문자를 제거한다.

print(int(a) + int(b) - int(c))
print(int(a + b) - int(c))