n = int(input())
arr = [list(map(int, input().split())) for _ in range(n)]   # index 0 = h(입력 층수), index 1 = w(입력 호수), index 2 = N(N번째 손님)

for i in range(n):
    result_w = 1 + int(arr[i][2] / arr[i][0])  # result_w(결과 호수) = 1 + N(N번째 손님) / h(입력 층수)의 내림
    result_h = arr[i][2] % arr[i][0]    # result_h(결과 층수) = N(N번째 손님) % h(입력 층수)
    
    if result_h == 0:   # 나머지를 이용해 구한 result_h가 0이면 꼭대기 층이므로 h(입력 층수)를 넣어야 한다.
        result_h = arr[i][0]
        result_w -= 1

    if result_w < 10:
        print(result_h, 0, result_w, sep = '')
    else:
        print(result_h, result_w, sep = '')