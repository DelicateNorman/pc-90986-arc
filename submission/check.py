"""Exact checks on finite instances of the analytic proof. Python 3, standard library."""
from fractions import Fraction as F
from itertools import product


def weights(signs):
    """Represent weights by integers scaled by the square of the period."""
    d = len(signs)
    assert len(set(signs)) == 2
    # Count consecutive neighbors of the same sign to left and right.
    w = []
    for j, s in enumerate(signs):
        run = []
        for step in (-1, 1):
            m = 0
            while signs[(j + step * (m + 1)) % d] == s:
                m += 1
            run.append(m)
        w.append(d * d + run[0] * run[1])
    return w


def verify(signs, w):
    d = len(signs)
    if len(w) != d or min(w) <= 0:
        return False
    # Form the wave-identity coefficients by adding both translates.
    # In the two-cell case the translates have the same index.
    lam = [0] * d
    for j, s in enumerate(signs):
        for step in (-1, 1):
            k = (j + step) % d
            if s != signs[k] and w[j] != w[k]:
                return False
            lam[k] += signs[k] * s * w[j]
    return all((2 * u - v) * (d * d) >= u for u, v in zip(w, lam))


def lists():
    count = 0
    for n in range(1, 8):
        for s in product((-1, 1), repeat=2*n):
            if len(set(s)) > 1:
                assert verify(s, weights(s))
                count += 1
    print("cyclic sign lists checked", count)
    # A long constant segment needs a strict gap even in its interior.
    s = (1, 1, 1, -1, -1, -1)
    assert not verify(s, [1] * len(s))
    z = weights(s)
    z[0] += 1
    assert not verify(s, z)
    print("constant weights on a long run and mismatched interface weights rejected")


def masks():
    # The cell [0,m] carries one point a and periodically reflected copies.
    m = 30
    masks = set()
    count = 0
    for a, y in product(range(1, m), repeat=2):
        centers = [(j, j*m + (a if j % 2 == 0 else m-a)) for j in range(-4, 5)]
        for r in range(m):
            mask = tuple(j for j, x in centers if abs(y-x) <= r)
            masks.add(mask)
            assert mask in [(), (0,), (-1, 0), (0, 1)]
            count += 1
    print("folded source masks checked", count, sorted(masks))
    # Ignoring the null-set restriction on the radius gives a false pointwise claim.
    a, y, r = 3, 27, m
    val = sum(s for x, s in [(-a, -1), (a, 1), (2*m-a, -1)] if abs(x-y) <= r)
    assert val == -1
    print("at radius exactly h a pointwise multiplier can be", val)


def recurrence():
    # Independent rational dual weights instead of the sines.
    for d in range(2, 82, 2):
        # For m=2*d^2+1, z_i=i(m-i) has second difference -2. The gap term compensates it.
        m = 2*d*d + 1
        z = [i*(m-i) for i in range(m+1)]
        coeff = [0]*(m+1)
        for i in range(1, m):
            coeff[i-1] += z[i]*d*d
            coeff[i] -= z[i]*(2*d*d-1)
            coeff[i+1] += z[i]*d*d
        assert min(coeff) >= 0 and coeff[0] > 0 and coeff[-1] > 0
    print("rational dual check for the recurrence passed through 80 cells")


def cone(width, p, wrong=False, reverse=False):
    # On a run of width H, use e=(x-t)_+ (H-x-t)_+/2.
    # v=t-H/2, q=2 in its moving interior. Mirroring the sign does not
    # affect either energy. Cell width is one, D alternates between 0 and 1.
    H = F(width)
    energy = loss = F(0)
    for j in range(width):
        tau = 1 if (j + reverse) % 2 == 0 else -1
        c = p + (0 if tau == 1 else 1) - tau*j
        # t=c+tau*x. Split where t meets a cone side and at the cone apex.
        cuts = {F(j), F(j+1)}
        for x in [H/2, (H-c)/2 if tau == 1 else c/2]:
            if j < x < j+1:
                cuts.add(x)
        cuts = sorted(cuts)
        for a, b in zip(cuts, cuts[1:]):
            def integrand(x):
                t = c + tau*x
                end = min(x, H-x)
                M = H/2 - x + (-tau if wrong else tau)*(t-H/2)
                return M*M/2, H*(end-t) - (end*end-t*t)
            mid = (a+b)/2
            if c+tau*mid >= min(mid, H-mid):
                continue
            for x, w in [(a,1), (mid,4), (b,1)]:
                e, q = integrand(x)
                energy += (b-a)*w*e/6
                loss += (b-a)*w*q/6
    return energy, loss


def fluxes():
    count = positive = 0
    for w in range(1, 16):
        for p, r in product([F(k, 7) for k in range(57)], [False, True]):
            a, b = cone(w, p, reverse=r)
            assert a == b >= 0
            positive += a > 0
            count += 1
    print("exact moving-cone flux identities", count, "positive energies", positive)
    a, b = cone(6, F(1,7), wrong=True)
    assert a != b
    print("reversed flux sign rejected", a, "!=", b)


if __name__ == "__main__":
    lists()
    masks()
    recurrence()
    fluxes()
