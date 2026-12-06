n = int(input())

strings = {}

for _ in range(n):
    s = input().strip()
    strings[s] = strings.get(s, 0) + 1

q = int(input())

for _ in range(q):
    query = input().strip()
    print(strings.get(query, 0))
