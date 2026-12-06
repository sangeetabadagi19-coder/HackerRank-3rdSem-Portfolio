n, q = map(int, input().split())

seqList = [[] for _ in range(n)]
lastAnswer = 0

for _ in range(q):
    t, x, y = map(int, input().split())
    idx = (x ^ lastAnswer) % n

    if t == 1:
        seqList[idx].append(y)
    else:
        lastAnswer = seqList[idx][y % len(seqList[idx])]
        print(lastAnswer)
