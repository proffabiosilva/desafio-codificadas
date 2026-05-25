n, m = map(int, input().split())
precos = list(map(int, input().split()))
precos.sort()
candidatos = precos[:m]
ganho = sum(p for p in candidatos if p < 0)
print(-ganho)