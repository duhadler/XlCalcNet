# -*- coding: utf-8 -*-
"""
@author: DH
"""


from xlcalcnet.dist_base import ctx_rv_cont



# %% 20 Closed form distributions, based on the error function



class ctx_levy(ctx_rv_cont):

    def __init__(self, ctx, a, b):
        self.set_ctx(ctx)

        self.a = ctx.t(a)
        self.b = ctx.t(b)

        self.set_rangeleft(-ctx.inf)
        self.set_rangeright(ctx.inf)

        self.set_supportleft(self.a)
        self.set_supportright(ctx.inf)


    def pdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        s = ctx.sqrt(self.b / (2 * ctx.pi))
        t = ctx.exp(-self.b / (2 * (x - self.a)))
        u = ctx.power(x-self.a, ctx.t("1.5"))
        return s * t / u

    def cdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        s = ctx.sqrt(self.b / (2 * (x-self.a)))
        return ctx.erfc(s)

    def sf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        s = ctx.sqrt(self.b / (2 * (x-self.a)))
        return ctx.erf(s)

    def qtf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        s1 = ctx.erfc_inv(q)
        s1 = 2 * s1 * s1
        return self.a + self.b / s1

    def isf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        s1 = ctx.erf_inv(q)
        s1 = 2 * s1 * s1
        return self.a + self.b / s1

    def c_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        return ctx.exp(self.a * t * ctx.j - ctx.sqrt(-2 * ctx.j * self.b * t))



    def mode(self):
        return self.a + self.b / 3

    def m_x(self, t):
        ctx = self.ctx
        return ctx.nan

    def k_x(self, t):
        ctx = self.ctx
        return ctx.nan

    def moments(self, k):
        ctx = self.ctx
        return [ctx.nan] * (k+1)

    def cumulants(self, k):
        ctx = self.ctx
        return [ctx.nan] * (k+1)


class ctx_lognormal(ctx_rv_cont):

    def __init__(self, ctx, a, b):
        self.set_ctx(ctx)

        self.set_rangeleft(ctx.t(0))
        self.set_rangeright(ctx.maxvalue())

        self.set_supportleft(ctx.t(0))
        self.set_supportright(ctx.maxvalue())

        self.a = ctx.t(a)
        self.b = ctx.t(b)

    def pdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        e = ctx.log(x) - self.a
        e *= -e
        e /= 2 * self.b * self.b
        result = ctx.exp(e)
        result /= self.b * ctx.sqrt(2 * ctx.pi) * x
        return result

    def cdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        x = ctx.log(x)
        s = self.b * ctx.sqrt(2)
        return ctx.t("0.5") * ctx.erfc(-(x - self.a) / s)

    def sf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        x = ctx.log(x)
        s = self.b * ctx.sqrt(2)
        return ctx.t("0.5") * ctx.erfc((x - self.a) / s)


    def qtf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        s = self.b * ctx.sqrt(2)
        return ctx.exp(self.a - s * ctx.erfc_inv(2*q))

    def isf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        s = self.b * ctx.sqrt(2)
        return ctx.exp(self.a + s * ctx.erfc_inv(2*q))


    def mode(self):
        return self.ctx.exp(self.a - self.b*self.b)

    def c_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        b2 = self.b*self.b
        V = ctx.lambert_w0(-ctx.j* t * b2 * ctx.exp(self.a))
        res = ctx.exp(-(V*V + 2*V) / (2*b2))
        res = res / ctx.sqrt(1+V)
        return res


    def m_x(self, t):
        ctx = self.ctx
        return ctx.nan

    def k_x(self, t):
        ctx = self.ctx
        return ctx.nan



    def moments(self, k):
        ctx = self.ctx
        k = int(k)
        raw = [0] * (k+1)
        raw[0] = ctx.t(1)
        for n in range(1, k+1):
            raw[n] = ctx.exp(n * self.a + n*n * self.b*self.b / 2)
        return raw



class ctx_moyal(ctx_rv_cont):

    def __init__(self, ctx, a, b):
        self.set_ctx(ctx)

        self.set_rangeleft(-ctx.inf)
        self.set_rangeright(ctx.inf)

        self.set_supportleft(ctx.lowestvalue())
        self.set_supportright(ctx.maxvalue())

        self.a = ctx.t(a)
        self.b = ctx.t(b)

    def pdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        t1 = (x - self.a) / (2 * self.b)
        t2 = ctx.t("0.5") * ctx.exp(-(x-self.a)/self.b)
        s = self.b * ctx.sqrt(2 * ctx.pi)
        return ctx.exp(-t1 - t2) / s

    def cdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        s = ctx.exp(-(x - self.a) / (2 * self.b)) / ctx.sqrt(2)
        return ctx.erfc(s)

    def sf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        s = ctx.exp(-(x - self.a) / (2 * self.b)) / ctx.sqrt(2)
        return ctx.erf(s)

    def qtf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        s1 = ctx.erfc_inv(q)
        s1 = 2 * s1 * s1
        return self.a - self.b * ctx.ln(s1)

    def isf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        s1 = ctx.erf_inv(q)
        s1 = 2 * s1 * s1
        return self.a - self.b * ctx.ln(s1)

    def mode(self):
        return self.a

    def c_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        it = ctx.j * t
        res = ctx.exp(it * self.a) * ctx.pow(2, -it * self.b) / ctx.sqrt(ctx.pi)
        res = res * ctx.gamma(ctx.t(0.5) - it * self.b)
        return res

    def cumulants(self, k):
        ctx = self.ctx
        kappa = [ctx.t(0)] * (k+1)
        kappa[0] = ctx.t(0)
        kappa[1] = self.a + (ctx.log(2) + ctx.egamma) * self.b
        for n in range(2, k+1):
            kappa[n] = self.b**n * ctx.factorial(n-1) * (2**n -1) * ctx.zeta(n)
        return kappa


class ctx_normal(ctx_rv_cont):

    def __init__(self, ctx, mu, sigma):
        self.set_ctx(ctx)

        self.set_rangeleft(-ctx.inf)
        self.set_rangeright(ctx.inf)

        self.set_supportleft(-ctx.inf)
        self.set_supportright(ctx.inf)

        self.mu = ctx.t(mu)
        self.sigma = ctx.t(sigma)

    def pdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        t = ctx.exp(-(x - self.mu)**2 / (2 * self.sigma**2))
        s = self.sigma * ctx.sqrt(2 * ctx.pi)
        return t / s

    def cdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        s = self.sigma * ctx.sqrt(2)
        return ctx.t("0.5") * ctx.erfc(-(x - self.mu) / s)

    def sf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        s = self.sigma * ctx.sqrt(2)
        return ctx.t("0.5") * ctx.erfc((x - self.mu) / s)

    def qtf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        s = self.sigma * ctx.sqrt(2)
        return self.mu - s * ctx.erfc_inv(2*q)

    def isf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        s = self.sigma * ctx.sqrt(2)
        return self.mu + s * ctx.erfc_inv(2*q)

    def mode(self):
        return self.mu

    def c_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        return ctx.exp(ctx.j * self.mu * t - self.sigma*self.sigma *t*t /2)

    def m_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        return ctx.exp(self.mu * t + self.sigma*self.sigma *t*t /2)



    def cumulants(self, k):
        ctx = self.ctx
        kappa = [ctx.t(0)] * (k+1)
        kappa[0] = ctx.t(0)
        kappa[1] = self.mu
        if k>= 2: kappa[2] = self.sigma * self.sigma
        return kappa


class ctx_skewnormal(ctx_rv_cont):

    def __init__(self, ctx, a, b, c):
        self.set_ctx(ctx)

        self.set_rangeleft(-ctx.inf)
        self.set_rangeright(ctx.inf)

        self.set_supportleft(ctx.lowestvalue())
        self.set_supportright(ctx.maxvalue())

        self.a = ctx.t(a)
        self.b = ctx.t(b)
        self.c = ctx.t(c)
        self.d = self.c / ctx.sqrt(1 + self.c * self.c)


    def pdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        t1 = (2/self.b) * ctx.ndens( (x-self.a)/self.b)
        t2 = ctx.ndis(self.c*(x-self.a)/self.b)
        return t1 * t2

    def cdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        t1a = ctx.ndis((x-self.a)/self.b)
        t2 = 2 * ctx.owen_t((x-self.a)/self.b, self.c)
        return t1a - t2

    def sf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        t1b = ctx.ndis(-(x-self.a)/self.b)
        t2 = 2 * ctx.owen_t((x-self.a)/self.b, self.c)
        return t1b + t2


    def qtf(self, q):
        from xlcalcnet import qreal
        ctx = self.ctx
        q = ctx.t(q)
        if ctx.name == 'apm':
            qs = q.mid().str(radius=False)
            a_s = self.a.mid().str(radius=False)
            bs = self.b.mid().str(radius=False)
            cs = self.c.mid().str(radius=False)
        else:
            qs = str(q)
            a_s = str(self.a)
            bs = str(self.b)
            cs = str(self.c)
        dist = qreal.dist_skewnormal(a_s, bs, cs)
        res = dist.qtf(qs)
        return self.ctx.t(str(res))


    def isf(self, q):
        from xlcalcnet import qreal
        ctx = self.ctx
        q = ctx.t(q)
        if ctx.name == 'apm':
            qs = q.mid().str(radius=False)
            a_s = self.a.mid().str(radius=False)
            bs = self.b.mid().str(radius=False)
            cs = self.c.mid().str(radius=False)
        else:
            qs = str(q)
            a_s = str(self.a)
            bs = str(self.b)
            cs = str(self.c)
        dist = qreal.dist_skewnormal(a_s, bs, cs)
        res = dist.isf(qs)
        return self.ctx.t(str(res))


    def mode(self):
        from xlcalcnet import qreal
        ctx = self.ctx
        if ctx.name == 'apm':
            a_s = self.a.mid().str(radius=False)
            bs = self.b.mid().str(radius=False)
            cs = self.c.mid().str(radius=False)
        else:
            a_s = str(self.a)
            bs = str(self.b)
            cs = str(self.c)
        dist = qreal.dist_skewnormal(a_s, bs, cs)
        res = dist.mode()
        return self.ctx.t(str(res))


    def c_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        it = ctx.j * t
        res = 2 * ctx.exp(it*self.a - self.b*self.b * t*t /2) * ctx.ndis(it * self.b*self.d)
        return res


    def m_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        res = 2 * ctx.exp(t*self.a + self.b*self.b * t*t /2) * ctx.ndis(t * self.b*self.d)
        return res



    def moments(self, k):
        ctx = self.ctx
        a = self.a
        b = self.b
        c = self.c
        d = c / ctx.sqrt(1 + c**2)
        c = ctx.sqrt(2 / ctx.pi)

        ez = [ctx.t(0)] * (k + 1)
        ez[0] = ctx.t(1)
        if k >= 1:
            ez[1] = c * d

        double_fact = ctx.t(1)
        one_minus_d2 = ctx.t(1) - d**2
        for r in range(2, k + 1):
            if r % 2 == 0:
                ez[r] = (r - 1) * ez[r - 2]
            else:
                l = (r - 1) // 2
                double_fact *= 2 * l - 1
                ez[r] = 2 * l * ez[r - 2] + c * double_fact * d * (one_minus_d2**l)

        if a == ctx.t(0):
            return [(b**n) * ez[n] for n in range(k + 1)]

        raw = [ctx.t(0)] * (k + 1)
        raw[0] = ctx.t(1)
        b_pow = [b**r for r in range(k + 1)]
        a_pow = [a**r for r in range(k + 1)]

        binom = [ctx.t(1)]
        for n in range(1, k + 1):
            binom = [ctx.t(1)] + [binom[r - 1] + binom[r] for r in range(1, n)] + [ctx.t(1)]
            raw[n] = ctx.fsum(binom[r] * a_pow[n - r] * b_pow[r] * ez[r] for r in range(n + 1))
            raw[n] = ctx.t(raw[n])
        return raw




class ctx_wald(ctx_rv_cont):

    def __init__(self, ctx, a_pow, b):
        self.set_ctx(ctx)

        self.set_supportleft(ctx.t(0))
        self.set_supportright(ctx.maxvalue())

        self.set_rangeleft(ctx.t(0))
        self.set_rangeright(ctx.maxvalue())

        self.a_pow = ctx.t(a_pow)
        self.b = ctx.t(b)

    def pdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        c = ctx.sqrt(self.b / (2*ctx.pi*x*x*x))
        s = ctx.exp(-(self.b*(x-self.a_pow)*(x-self.a_pow))/(2*x*self.a_pow**2))
        return c * s

    def cdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        t1 = ctx.sqrt(self.b/x) * (x/self.a_pow - 1)
        t2 = -ctx.sqrt(self.b/x) * (x/self.a_pow + 1)
        s1a = ctx.ndis(t1)
        s2 = ctx.ndis(t2)
        c = ctx.exp(2*self.b/self.a_pow)
        return s1a + c * s2

    def sf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        t1 = ctx.sqrt(self.b/x) * (x/self.a_pow - 1)
        t2 = -ctx.sqrt(self.b/x) * (x/self.a_pow + 1)
        s1b = ctx.ndis(-t1)
        s2 = ctx.ndis(t2)
        c = ctx.exp(2*self.b/self.a_pow)
        return s1b - c * s2

    def qtf(self, q):
        from xlcalcnet import qreal
        ctx = self.ctx
        q = ctx.t(q)
        if ctx.name == 'apm':
            qs = q.mid().str(radius=False)
            mus = self.a_pow.mid().str(radius=False)
            bs = self.b.mid().str(radius=False)
        else:
            qs = str(q)
            mus = str(self.a_pow)
            bs = str(self.b)
        dist = qreal.dist_wald(mus, bs)
        res = dist.qtf(qs)
        return self.ctx.t(str(res))


    def isf(self, q):
        from xlcalcnet import qreal
        ctx = self.ctx
        q = ctx.t(q)
        if ctx.name == 'apm':
            qs = q.mid().str(radius=False)
            mus = self.a_pow.mid().str(radius=False)
            bs = self.b.mid().str(radius=False)
        else:
            qs = str(q)
            mus = str(self.a_pow)
            bs = str(self.b)
        dist = qreal.dist_wald(mus, bs)
        res = dist.isf(qs)
        return self.ctx.t(str(res))


    def mode(self):
        ctx = self.ctx
        f =  (3*self.a_pow) / (2*self.b)
        return self.a_pow * ( ctx.sqrt(1 + f*f) - f )

    def c_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        return ctx.exp( (self.b/self.a_pow) * (1 - ctx.sqrt(1 - (2*self.a_pow*self.a_pow * ctx.j*t)/self.b )))


    def cumulants(self, k):
        ctx = self.ctx
        kappa = [ctx.t(0)] * (k+1)
        kappa[0] = ctx.t(0)
        for n in range(1, k+1):
            res1 = ctx.factorial(2*n-2) * self.a_pow ** (2*n-1)
            res2 = 2**(n-1) * ctx.factorial(n-1) * self.b**(n-1)
            kappa[n] = res1 / res2
        return kappa









