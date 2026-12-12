"""Rational certificate for the square parking nonreal-root lower bound."""
from fractions import Fraction as Q
from math import comb, isqrt

b, c = Q(41, 50), Q(-3, 20)
N = 340


def atan_inv(q):
    terms = [Q((-1)**k, (2*k+1)*q**(2*k+1)) for k in range(26)]
    return sum(terms), sum(terms[:-1])


def constants():
    # Machin's identity, arcsin series and a square root, all enclosed.
    a, A = atan_inv(5)
    d, D = atan_inv(239)
    pi_lo, pi_hi = 16*a-4*D, 16*A-4*d
    r = -c/b
    s = sum(comb(2*k, k)*r**(2*k+1)/(4**k*(2*k+1)) for k in range(24))
    angle = (Q(1, 2)-(s+r**49/(1-r*r))/pi_lo, Q(1, 2)-s/pi_hi)
    scale = 10**30
    root = isqrt(6499*scale**2)
    sine = (Q(root, 82*scale)/pi_hi, Q(root+1, 82*scale)/pi_lo)
    return angle, sine


def moments():
    # Each integral divided by pi is represented by coefficients of
    # 1, theta_0/pi, sin(theta_0)/pi.
    full = [(Q(1), Q(0), Q(0)), (c, Q(0), Q(0))]
    right = [(Q(0), Q(1), Q(0)), (Q(0), c, b)]
    for k in range(2, 2*N+7):
        for table in (full, right):
            table.append(tuple(((2*k-1)*c*y+(k-1)*(b*b-c*c)*x)/k
                               for x, y in zip(table[-2], table[-1])))
    return full, right


def kernel():
    # Sum k p_k T_k((x-c)/b), with p(q)=(40q^3+15q^2-9q-1)^2.
    base = [-1, -9, 15, 40]
    coeff = [sum(a*b0 for i, a in enumerate(base)
                 for j, b0 in enumerate(base) if i+j == k) for k in range(7)]
    assert coeff == [1, 18, 51, -350, -495, 1200, 1600]
    assert sum(k*abs(pk) for k, pk in enumerate(coeff)) < 20000
    lag = [sum(x*y for x, y in zip(base, base[k:])) for k in range(4)]
    assert lag == [1907, 474, -375, -40]
    assert 2657+Q(1188**2, 6000) < 2893
    last, cur = [Q(0)]*7, [Q(1)]+[Q(0)]*6
    result = [Q(0)]*7
    for k, pk in enumerate(coeff):
        result = [v+k*pk*w for v, w in zip(result, cur)]
        nxt = [(2*(x-c*y)/b-z) for x, y, z in zip([0]+cur, cur, last)]
        if not k:
            nxt = [v/2 for v in nxt]
        last, cur = cur, nxt
    return result


def certificate():
    full, right = moments()
    weights = kernel()
    # Coefficients of log(sum z^k/(2k+1)) via its logarithmic derivative.
    log_h = [Q(0)]
    total = [Q(0)]*3
    for j in range(1, N+1):
        v = Q(j, 2*j+1)-sum(k*log_h[k]/(2*(j-k)+1) for k in range(1, j))
        log_h.append(v/j)
        left = Q(1, 2*j*(2*j+1))
        for index in range(3):
            total[index] -= sum(w*(left*full[2*j+i][index]
                                   +(log_h[j]-left)*right[2*j+i][index])
                                for i, w in enumerate(weights))
    lo = hi = total[0]
    for value, (a, A) in zip(total[1:], constants()):
        lo += min(value*a, value*A)
        hi += max(value*a, value*A)
    tail = 20000*Q(97, 100)**(2*N+2)/(1-Q(97, 100)**2)
    assert lo-tail > Q(826, 100) and hi+tail < Q(828, 100)
    assert 1+2893*Q(1, 400) < Q(826, 100)
    print("Certified integral in (8.26, 8.28)")


if __name__ == "__main__":
    certificate()
