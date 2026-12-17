import numpy as np, math
from scipy.integrate import quad
pi=math.pi
# square wave partial sums max
x=np.linspace(1e-6,pi/2,400001)
for N in [1,3,10,50,200,1000]:
    s=sum(4/pi*np.sin((2k-1)*x)/(2k-1) for k in range(1,N+1)) if False else None
