from decimal import Decimal as D, getcontext
from fractions import Fraction as F
import math
getcontext().prec = 80
PI = D("3.14159265358979323846264338327950288419716939937510582097494459230781640628620899")
def sq(x): return x.sqrt()
print("== Archimedes")
s = D(1); n = 6
while n <= 96:
    h = sq(1 - s*s/4); t = s/h
    inner = n*s/2; outer = n*t/2
    print(n, f"{inner:.7f} {outer:.7f}  err {float(PI-inner):.2g} {float(outer-PI):.2g}")
    s = sq(2 - sq(4 - s*s)); n *= 2
print("3 10/71 =", float(3+F(10,71)), " 3 1/7 =", float(3+F(1,7)))
print("== Newton")
def binom_half(k):
    c = F(1)
    for j in range(k): c *= (F(1,2)-j)
    for j in range(1,k+1): c /= j
    return c
for k in range(7): print(k, binom_half(k), binom_half(k)*(-1)**k)
S = F(0); s3 = sq(D(3))
print("pi/12+sqrt3/8 =", PI/12 + s3/8)
for N in range(1, 31):
    k = N-1
    S += binom_half(k)*(-1)**k * F(1, 2**(2*k+1)*(2*k+1))
    approx = 12*(D(S.numerator)/D(S.denominator) - s3/8)
    if N in (1,2,3,4,5,6,8,10,15,20,22,25,30): print(N, f"{approx:.12f}", f"{float(abs(approx-PI)):.2g}")
print("== Leibniz")
s = 0.0
from math import fsum
for N in (1,2,3,4,5,10,100,1000,10000):
    v = 4*fsum((-1)**k/(2*k+1) for k in range(N)); print(N, f"{v:.10f}", f"{abs(v-math.pi):.3g}")
print("== Machin complex")
z = complex(5,1)**4; print(z, z/complex(239,1))
a,b = 5+0j,0
w=(5+1j)
print((5+1j)**2,(5+1j)**4)
print("angle 5+i deg", math.degrees(math.atan(1/5)), "4x", 4*math.degrees(math.atan(1/5)), "atan1/239 deg", math.degrees(math.atan(1/239)))
print("== Machin terms")
def atan_part(x, N):
    return sum(((-1)**k * x**(2*k+1) / (2*k+1) for k in range(N)), F(0))
import decimal
def digits(v):
    e = abs(v-PI)
    return e
for N in range(1, 16):
    v = 4*(4*atan_part(F(1,5),N) - atan_part(F(1,239),N))
    vd = D(v.numerator)/D(v.denominator); e = abs(vd-PI)
    # count correct decimals after point
    sv = f"{vd:.40f}"; sp = f"{PI:.40f}"
    c = 0
    for x_, y_ in zip(sv[2:], sp[2:]):
        if x_==y_: c+=1
        else: break
    print(N, sv[:22], f"{float(e):.3g}", "matching decimals", c)
print("== Ramanujan")
getcontext().prec = 80
from math import factorial as f
acc = D(0)
for k in range(4):
    acc += D(f(4*k)*(1103+26390*k)) / D(f(k)**4 * 396**(4*k))
    pi_ = 1/(2*sq(D(2))/9801*acc)
    print(k+1, f"{pi_:.40f}", f"{float(abs(pi_-PI)):.3g}")
print("== Chudnovsky")
acc = D(0)
for k in range(4):
    acc += D((-1)**k * f(6*k)*(13591409+545140134*k)) / D(f(3*k)*f(k)**3) / (D(640320)**(3*k) * D(640320)*sq(D(640320)))
    pi_ = 1/(12*acc)
    print(k+1, f"{pi_:.50f}", f"{float(abs(pi_-PI)):.3g}")
print("== AGM")
getcontext().prec = 120
PIb = PI
a, b, t, p = D(1), 1/sq(D(2)), D(1)/4, D(1)
for i in range(1,6):
    an = (a+b)/2; b = sq(a*b); t -= p*(a-an)**2; p *= 2; a = an
    v = (a+b)**2/(4*t)
    print(i, f"{v:.30f}", f"{float(abs(v-PI)):.3g}")
