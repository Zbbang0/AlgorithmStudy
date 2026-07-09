print("===== 그리디 알고리즘 - 거스름돈 문제 =====")

money = 1260
coins = [500, 100, 50, 10]
count = 0

for coin in coins:
    coin_count = money // coin
    count += coin_count
    money %= coin

    print(coin, "원 동전 개수:", coin_count)

print("필요한 동전의 총 개수:", count)


print("\n===== 그리디 알고리즘 - 회의실 배정 예제 =====")

meetings = [
    (1, 4),
    (3, 5),
    (0, 6),
    (5, 7),
    (8, 9),
    (5, 9)
]

meetings.sort(key=lambda x: x[1])

end_time = 0
selected = []

for start, end in meetings:
    if start >= end_time:
        selected.append((start, end))
        end_time = end

print("선택된 회의:", selected)
print("진행 가능한 회의 수:", len(selected))


print("\n===== 이분탐색 =====")

arr = [1, 3, 5, 7, 9, 11, 13, 15]
target = 7

start = 0
end = len(arr) - 1
result = -1

while start <= end:
    mid = (start + end) // 2

    print("start:", start, "end:", end, "mid:", mid, "현재 값:", arr[mid])

    if arr[mid] == target:
        result = mid
        break
    elif arr[mid] < target:
        start = mid + 1
    else:
        end = mid - 1

if result != -1:
    print("찾은 값:", target)
    print("인덱스:", result)
else:
    print("값을 찾을 수 없습니다.")


print("\n===== 이분탐색 활용 - Lower Bound =====")

arr2 = [1, 2, 4, 4, 4, 5, 7]
target = 4

start = 0
end = len(arr2)

while start < end:
    mid = (start + end) // 2

    if arr2[mid] >= target:
        end = mid
    else:
        start = mid + 1

print(target, "이 처음 등장할 수 있는 위치:", start)


print("\n===== 동적계획법 DP - 피보나치 수열 =====")

n = 10
dp = [0] * (n + 1)

dp[1] = 1
dp[2] = 1

for i in range(3, n + 1):
    dp[i] = dp[i - 1] + dp[i - 2]

print(n, "번째 피보나치 수:", dp[n])
print("DP 테이블:", dp)


print("\n===== 동적계획법 DP - 1로 만들기 =====")

x = 10
dp = [0] * (x + 1)

for i in range(2, x + 1):
    dp[i] = dp[i - 1] + 1

    if i % 2 == 0:
        dp[i] = min(dp[i], dp[i // 2] + 1)

    if i % 3 == 0:
        dp[i] = min(dp[i], dp[i // 3] + 1)

print(x, "을 1로 만드는 최소 연산 횟수:", dp[x])
print("DP 테이블:", dp)


print("\n===== 유형별 알고리즘 문제 풀이 - 두 수의 합 =====")

numbers = [1, 2, 3, 4, 5, 7, 9]
target_sum = 10

left = 0
right = len(numbers) - 1
found = False

while left < right:
    total = numbers[left] + numbers[right]

    if total == target_sum:
        found = True
        print("두 수:", numbers[left], numbers[right])
        break
    elif total < target_sum:
        left += 1
    else:
        right -= 1

if not found:
    print("조건을 만족하는 두 수가 없습니다.")