import math
f=lambda x: math.exp(-x*x)
def mid(a,b,n):
    h=(b-a)/n; return sum(f(a+(i+.5)*h) for i in range(n))*h
for (L,h) in [(1,0.5),(2,0.5),(3,0.5),(4,0.5),(3,0.1),(5,0.1),(5,0.01)]:
    n=int(round(2*L/h)); v=mid(-L,L,n); print(L,h,n,f"{v:.7f}",f"{abs(v-math.sqrt(math.pi)):.2e}")
print("sqrtpi",math.sqrt(math.pi), "sqrt2pi", math.sqrt(2*math.pi), 1/math.sqrt(2*math.pi))
for k in (1,2,3): print(k, f"{math.erf(k/math.sqrt(2)):.6f}")
# outside fraction
print(1-math.erf(3/math.sqrt(2)))
