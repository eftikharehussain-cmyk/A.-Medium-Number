# A.-Medium-Number
t = int(input())
for _ in range(t):
	a, b, c = map(int, input().split())
	_max = max(a, b, c)
	_min = min(a, b, c)
	if a != _max and a != _min:
		print(a)
	if b != _max and b != _min:
		print(b)
	if c != _max and c != _min:
		print(c)
