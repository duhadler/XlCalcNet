# -*- coding: utf-8 -*-
"""
@author: DH
"""



from xlcalcnet.dist_base import ctx_rv_cont


# %% 22 Closed form distributions, based on the incomplete beta function


class ctx_beta(ctx_rv_cont):

    def __init__(self, ctx, a, b):
        self.set_ctx(ctx)
        self.a = ctx.t(a)
        self.b = ctx.t(b)

        self.set_rangeleft(0)
        self.set_rangeright(1)

        self.set_supportleft(0)
        self.set_supportright(1)

    def pdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        return ctx.ibeta_prime(self.a, self.b, x)




    def cdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        return ctx.ibeta(self.a, self.b, x)

    def sf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        return ctx.ibetac(self.a, self.b, x)

    def qtf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        return ctx.ibeta_inv(self.a, self.b, q)

    def isf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        return ctx.ibetac_inv(self.a, self.b, q)

    def mode(self):
        ctx = self.ctx
        if (self.a > 1) and (self.b > 1):
            return (self.a-1)/(self.a+self.b-2)
        else: return ctx.nan

    def c_x(self, t):
        ctx = self.ctx
        return ctx.hyperg_1f1(self.a, self.a+self.b, ctx.j*t)

    def m_x(self, t):
        ctx = self.ctx
        return ctx.hyperg_1f1(self.a, self.a+self.b, t)

    def moments(self, k):
        ctx = self.ctx
        k = int(k)
        a = self.a
        b = self.b
        raw = [0] * (k+1)
        raw[0] = ctx.t(1)
        for i in range(1, k+1):
            h = ctx.t(i)
            raw[i] = (ctx.gamma(a+h) * ctx.gamma(a+b)) / (ctx.gamma(a) * ctx.gamma(a+b+h))
        return raw




class ctx_fisher_f(ctx_rv_cont):

    def __init__(self, ctx, m, n):
        self.set_ctx(ctx)
        self.m = ctx.t(m)
        self.n = ctx.t(n)

        self.set_rangeleft(0)
        self.set_rangeright(ctx.maxvalue())

        self.set_supportleft(0)
        self.set_supportright(ctx.maxvalue())

    def pdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        res = self.m**(self.m/2) * self.n**(self.n/2) * x**((self.m-2)/2) * \
            (self.n+self.m*x)**(-(self.m+self.n)/2)
        res = res / ctx.exp(ctx.ln(ctx.beta(self.m/2, self.n/2)))
        return res

    def cdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        m = self.m
        n = self.n
        mx = m * x
        if (mx > n):
            return ctx.ibetac(n/2, m/2, n / (n + mx))
        else:
            return ctx.ibeta (m/2, n/2, mx / (n + mx))

    def sf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        m = self.m
        n = self.n
        mx = m * x
        if (mx > n):
            return ctx.ibeta (n/2, m/2, n / (n + mx))
        else:
            return ctx.ibetac(m/2, n/2, mx / (n + mx))





    def qtf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        x = ctx.ibeta_inv(self.m/2, self.n/2, q)
        return self.n * x / (self.m * (1-x))

    def isf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        x = ctx.ibetac_inv(self.m/2, self.n/2, q)
        return self.n * x / (self.m * (1-x))

    def mode(self):
        ctx = self.ctx
        m = self.m
        n = self.n
        if (m > 2):
            return ((m-2) * n) / (m * (n+2))
        else: return ctx.nan

    def c_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        m = self.m
        n = self.n
        res1 = ctx.gamma(m/2 + n/2) / ctx.gamma(n/2)
        res2 = ctx.hyperg_u(m/2, 1-n/2, -n/m * ctx.j * t )
        res = res1 * res2
        return res

    def m_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        return ctx.nan

    def k_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        return ctx.nan


    def moments(self, k):
        ctx = self.ctx
        k = int(k)
        m = self.m
        n = self.n
        raw = [0] * (k+1)
        raw[0] = ctx.t(1)
        for i in range(1, k+1):
            r = ctx.t(i)
            if (n > 2*r):
                raw[i] = ctx.pow(n/m, r)  * (ctx.gamma(r+m/2) * ctx.gamma(-r+n/2)) \
                    / (ctx.gamma(m/2) * ctx.gamma(n/2))
            else: raw[i] = ctx.nan
        return raw



class ctx_student_t(ctx_rv_cont):

    def __init__(self, ctx, n):
        self.set_ctx(ctx)
        self.n = ctx.t(n)

        self.set_rangeleft(-ctx.inf)
        self.set_rangeright(ctx.inf)

        self.set_supportleft(-ctx.inf)
        self.set_supportright(ctx.inf)

    def pdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        half = ctx.convert("0.5")
        C = (1 + (x * x) / (self.n * 1))
        h = ctx.loggamma((self.n + 1) / 2) - ctx.loggamma(self.n / 2)
        h = ctx.exp(h)
        h = h / ctx.sqrt(ctx.pi) / ctx.sqrt(self.n)
        res = h * (C ** (-((self.n / 2) + (half))))
        return res

    def cdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        half = ctx.convert("0.5")
        x2 = x * x
        if (self.n > 2 * x2):
            z = x2 / (self.n + x2)
            p = ctx.ibetac(half, self.n / 2, z) / 2
        else:
            z = self.n / (self.n + x2)
            p = ctx.ibeta(self.n / 2, half, z) / 2
        if (x > 0):
            return 1 - p
        else:
            return p

    def sf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        half = ctx.convert("0.5")
        x2 = x * x
        if (self.n > 2 * x2):
            z = x2 / (self.n + x2)
            p = ctx.ibetac(half, self.n / 2, z) / 2
        else:
            z = self.n / (self.n + x2)
            p = ctx.ibeta(self.n / 2, half, z) / 2
        if (x > 0):
            return p
        else:
            return 1 - p

    def qtf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        half = ctx.t(0.5)
        sign = 1
        if q < half:
            sign = -1
        pq = q
        if q > half:
            pq = 1-q
        x = ctx.ibeta_inv(self.n / 2, half, 2*pq)
        y = 1 - x
        t = sign * ctx.sqrt(self.n * y/x)
        return t

    def isf(self, q):
        return -self.qtf(q)

    def mode(self):
        return self.ctx.t(0)

    def c_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        n = self.n
        res1 = ctx.pow(ctx.sqrt(n) * ctx.abs(t), n/2)
        res2 = ctx.bessel_kv(n/2, ctx.sqrt(n) * ctx.abs(t))
        res3 = ctx.gamma(n/2) * ctx.pow(2, n/2 - 1)
        res = res1 *res2 / res3
        return res

    def m_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        return ctx.nan

    def k_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        return ctx.nan


    def moments(self, k):
        ctx = self.ctx
        k = int(k)
        n = self.n
        raw = [0] * (k+1)
        raw[0] = ctx.t(1)
        for i in range(1, k+1):
            r = ctx.t(i)
            if (n > r):
                if (i%2 == 0):
                    raw[i] = ctx.gamma((r+1)/2) * ctx.gamma((n-r)/2) * n**(r/2) / \
                        (ctx.sqrt(ctx.pi) * ctx.gamma(n/2))
                else: raw[i] = ctx.t(0)
            else: raw[i] = ctx.nan
        return raw








