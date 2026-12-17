import math


t=math.pi**2/6
print("pi2/6",t)
for N in [1,2,3,4,10,100,1000,10000]:
    s=math.fsum(1/n**2 for n in range(1,N+1)); print(N,f"{s:.7f}",f"{t-s:.7g}", 1/N)
# wallis
p=1.0
for k in range(1,10001):
    p*= (2*k)**2/((2*k-1)*(2*k+1))
    if k in (1,2,3,5,10,100,1000,10000): print("wallis",k,f"{p:.7f}",f"{math.pi/2-p:.3g}")
print("pi/2",math.pi/2)
for N in [10,100,1000]:
    s=math.fsum(1/n**4 for n in range(1,N+1)); print("z4",N,f"{s:.10f}")
print("pi4/90",math.pi**4/90)
N=10**6; print("z3",math.fsum(1/n**3 for n in range(1,N+1))+1/(2*N**2))
for N in [10,100,1000,10000,10**6]:
    print("H",N,math.fsum(1/n for n in range(1,N+1)))
print("1-1/6 check: 1/pi^2 * pi^2/6")
