import sys
 
input_data = sys.stdin.read().strip().split()
q = int(input_data[0])
outs = []
idx = 1
for _ in range(q):
    n = int(input_data[idx]); idx += 1
    a = b = c = 0
    while n % 2 == 0:
        a += 1
        n //= 2
    while n % 3 == 0:
        b += 1
        n //= 3
    while n % 5 == 0:
        c += 1
        n //= 5
    if n != 1:
        outs.append("-1")
    else:
        outs.append(str(a + 2*b + 3*c))
 
print("\n".join(outs))
