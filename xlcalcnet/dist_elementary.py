# -*- coding: utf-8 -*-
"""
@author: DH
"""

from xlcalcnet.dist_base import ctx_rv_cont


# %% 19 Closed form distributions, based on elementary functions


class ctx_arcsine(ctx_rv_cont):

    def __init__(self, ctx, a=0, b=1):
        self.set_ctx(ctx)

        self.a = ctx.t(a)
        self.b = ctx.t(b)

        self.set_rangeleft(a)
        self.set_rangeright(b)

        self.set_supportleft(a)
        self.set_supportright(b)


    def pdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        if (x<=self.a) or (x>=self.b): return ctx.nan
        res = 1 / (ctx.pi * ctx.sqrt((x-self.a)*(self.b-x)))
        if ctx.imag(res) == 0: return res
        else: return ctx.nan
        #return 1 / (ctx.pi * ctx.sqrt((x-self.a)*(self.b-x)))


    def cdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        if (x<=self.a) or (x>=self.b): return ctx.nan
        res = 2 * ctx.asin(ctx.sqrt((x-self.a)/(self.b-self.a))) / ctx.pi
        if ctx.imag(res) == 0: return res
        else: return ctx.nan


    def sf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        if (x<=self.a) or (x>=self.b): return ctx.nan
        res = 2 * ctx.acos(ctx.sqrt((x-self.a)/(self.b-self.a))) / ctx.pi
        if ctx.imag(res) == 0: return res
        else: return ctx.nan


    def qtf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        t = (ctx.sin(ctx.pi * q / 2))
        res = self.a + (self.b-self.a)*t * t
        if ctx.imag(res) == 0: return res
        else: return ctx.nan


    def isf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        t = (ctx.cos(ctx.pi * q / 2))
        res = self.a + (self.b-self.a)*t * t
        if ctx.imag(res) == 0: return res
        else: return ctx.nan



    def mode(self):
        ctx = self.ctx
        return ctx.nan


    def c_x(self, t):  # new version, new
        ctx = self.ctx
        #t = ctx.t(t)
        t = ctx.t(t) * ctx.j
        if (ctx.imag(t) == ctx.t(0)):
            t = ctx.real(t)
        res = ctx.exp(t * (self.b + self.a)/2) \
           * ctx.bessel_jv(0, t/ctx.j * (self.b - self.a)/2)
        return res


    def moments(self, k):
        ctx = self.ctx
        mu = [ctx.t(0)] * (k+1)
        mu[0] = ctx.t(1)
        mu[1] = (self.a + self.b) / 2
        for n in range(2, k+1):
            mu[n] = ( (n-ctx.t(0.5)) * (self.a+self.b) * mu[n-1] - (n-1) * self.a*self.b*mu[n-2] ) / n
        return mu


class ctx_cauchy(ctx_rv_cont):

    def __init__(self, ctx, a, b):
        self.set_ctx(ctx)

        self.set_rangeleft(-ctx.inf)
        self.set_rangeright(ctx.inf)

        self.set_supportleft(-ctx.inf)
        self.set_supportright(ctx.inf)

        self.a = ctx.t(a)
        self.b = ctx.t(b)

    def pdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        pi = ctx.pi
        return 1 / (pi*self.b*(1 + (x - self.a) * (x - self.a) / \
                               (self.b * self.b)))

    def cdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        return ctx.atan2(1, -((x - self.a) / self.b)) / ctx.pi
##        half = ctx.convert("0.5")
##        pi_inv = 1 / ctx.pi
##        t = pi_inv * ctx.atan((x - self.a) / self.b)
##        return half + t


    def sf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        return ctx.atan2(1, ((x - self.a) / self.b)) / ctx.pi
##        half = ctx.convert("0.5")
##        pi_inv = 1 / ctx.pi
##        t = pi_inv * ctx.atan((x - self.a) / self.b)
##        return half - t

    def qtf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        half = ctx.convert("0.5")
        if q == half:
            return self.a
        p1 = q
        pi = ctx.pi
        t = self.b / ctx.tan(pi * p1)
        return self.a - t

    def isf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        half = ctx.convert("0.5")
        if q == half:
            return self.a
        p1 = q
        pi = ctx.pi
        t = self.b / ctx.tan(pi * p1)
        return self.a + t


    def mode(self):
        return self.a


    def c_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        return ctx.exp(self.a*t*ctx.j - self.b*ctx.fabs(t))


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


class ctx_exponential(ctx_rv_cont):

    def __init__(self, ctx, lambda1):
        self.set_ctx(ctx)
        self.lambda1 = ctx.t(lambda1)

        self.set_rangeleft(0)
        self.set_rangeright(ctx.inf)

        self.set_supportleft(ctx.lowestvalue())
        self.set_supportright(ctx.maxvalue())


    def pdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        return self.lambda1 * ctx.exp(-self.lambda1 * x)

    def cdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        return -ctx.expm1(-x * self.lambda1)

    def sf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        return ctx.exp(-x * self.lambda1)

    def qtf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        return -ctx.log1p(-q) / self.lambda1

    def isf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        return -ctx.log(q) / self.lambda1

    def mode(self):
        return self.ctx.t(0)

    def c_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        return self.lambda1 / (self.lambda1 - t*ctx.j)

    def m_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        if (t>=self.lambda1): return ctx.nan
        else: return self.lambda1 / (self.lambda1 - t)

    def k_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        if (t>=self.lambda1): return ctx.nan
        else: return ctx.log(self.m_x(t))


    def moments(self, k):
        ctx = self.ctx
        k = int(k)
        raw = [0] * (k+1)
        raw[0] = ctx.t(1)
        for n in range(1, k+1):
            raw[n] = ctx.factorial(n) / (self.lambda1**n)
        return raw


class ctx_gumbel(ctx_rv_cont):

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
        c = ctx.exp(-(x - self.a) / self.b)
        return c * ctx.exp(-c) / self.b

    def cdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        c = ctx.exp(-(x - self.a) / self.b)
        return ctx.exp(-c)

    def sf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        c = ctx.exp(-(x - self.a) / self.b)
        return -ctx.expm1(-c)

    def qtf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        return self.a - ctx.log(-ctx.log(q)) * self.b

    def isf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        return self.a - ctx.log(-ctx.log1p(-q)) * self.b

    def mode(self):
        return self.a

    def c_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        res = ctx.gamma(1 - ctx.j*self.b*t) * ctx.exp(ctx.j*self.a * t)
        return res

    def m_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        res = ctx.gamma(1 - self.b*t) * ctx.exp(self.a * t)
        return res

    def k_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        res = self.a * t + ctx.log(ctx.gamma(1 - self.b*t))
        if ctx.imag(res) != ctx.t(0): return ctx.nan
        else: return res


    def cumulants(self, k):
        ctx = self.ctx
        kappa = [ctx.t(0)] * (k+1)
        kappa[0] = ctx.t(0)
        kappa[1] = self.a + ctx.egamma * self.b
        for n in range(2, k+1):
            kappa[n] = ctx.factorial(n-1) * ctx.zeta(n)
        return kappa


class ctx_hyperexponential(ctx_rv_cont):

    def __init__(self, ctx, w, l):

        self.set_ctx(ctx)

        self.set_rangeleft(0)
        self.set_rangeright(ctx.inf)

        self.set_supportleft(ctx.minposvalue())
        self.set_supportright(ctx.maxvalue())

        self.wlen = len(w)
        self.w = [ctx.t(0)] * (self.wlen+0)
        self.l = [ctx.t(0)] * (self.wlen+0)

        self.lmin = ctx.t(ctx.inf)
        for i in range(self.wlen):
            self.w[i] = ctx.t(w[i])
            self.l[i] = ctx.t(l[i])
            if self.l[i] < self.lmin: self.lmin = self.l[i]

        wsum = 0
        for i in range(self.wlen):
            wsum  += self.w[i]
        for i in range(self.wlen):
            self.w[i] /= wsum


    def pdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        res1 = ctx.t(0)
        for i in range(self.wlen):
            res1 += self.w[i] * self.l[i] * ctx.exp(-self.l[i]*x)
        return res1


    def cdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        cdf_ = 0
        for i in range(self.wlen):
            cdf_ += self.w[i] * ctx.expm1(-self.l[i]*x)
        cdf_ = -cdf_
        return cdf_

    def sf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        sf_ = 0
        for i in range(self.wlen):
            sf_  += self.w[i] * ctx.exp(-self.l[i]*x)
        return sf_


    def qtf(self, q):
        from xlcalcnet import qreal
        ctx = self.ctx
        q = ctx.t(q)
        if ctx.name == 'apm': qs = q.mid().str(radius=False)
        else: qs = str(q)
        q = qreal.t(q)
        #print("qs:", qs)
        wlist = qreal.VecParams(self.wlen)
        llist = qreal.VecParams(self.wlen)
        if ctx.name == 'apm':
            for i in range(self.wlen):
                wlist[i] = qreal.t(self.w[i].mid().str(radius=False))
                llist[i] = qreal.t(self.l[i].mid().str(radius=False))
        else:
            for i in range(self.wlen):
                wlist[i] = qreal.t(str(self.w[i]))
                llist[i] = qreal.t(str(self.l[i]))

        dist = qreal.dist_hyperexponential(wlist, llist)
        res = dist.qtf(qs)
        return self.ctx.t(str(res))



    def isf(self, q):
        from xlcalcnet import qreal
        ctx = self.ctx
        q = ctx.t(q)
        if ctx.name == 'apm': qs = q.mid().str(radius=False)
        else: qs = str(q)
        q = qreal.t(q)
        #print("qs:", qs)
        wlist = qreal.VecParams(self.wlen)
        llist = qreal.VecParams(self.wlen)
        if ctx.name == 'apm':
            for i in range(self.wlen):
                wlist[i] = qreal.t(self.w[i].mid().str(radius=False))
                llist[i] = qreal.t(self.l[i].mid().str(radius=False))
        else:
            for i in range(self.wlen):
                wlist[i] = qreal.t(str(self.w[i]))
                llist[i] = qreal.t(str(self.l[i]))

        dist = qreal.dist_hyperexponential(wlist, llist)
        res = dist.isf(qs)
        return self.ctx.t(str(res))


    def mode(self):
        return self.ctx.t(0)


    def c_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        s = ctx.t(0)
        for j in range(self.wlen):
            s += self.w[j] * self.l[j] / (self.l[j] - ctx.j * t)
        return s


    def m_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        if self.lmin <= t: return ctx.nan
        s = ctx.t(0)
        for j in range(self.wlen):
            s += self.w[j] * self.l[j] / (self.l[j] - t)
        return s



    def moments(self, k):
        ctx = self.ctx
        k = int(k)
        raw = [ctx.t(0)] * (k+1)
        raw[0] = ctx.t(1)
        for r in range(1, k+1):
            s = ctx.t(0)
            for j in range(self.wlen):
                s += self.w[j] / (self.l[j]**r)
            res = s * ctx.factorial(r)
            raw[r] = res
        return raw


class ctx_kumaraswamy(ctx_rv_cont):

    def __init__(self, ctx, a, b):
        self.set_ctx(ctx)

        self.set_rangeleft(0)
        self.set_rangeright(1)

        self.set_supportleft(0)
        self.set_supportright(1)

        self.a = ctx.t(a)
        self.b = ctx.t(b)

    def pdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        r = ctx.powm1(x, self.a)
        t = ctx.power(-r, self.b-1)
        s = ctx.power(x, self.a-1)
        return self.a*self.b*s*t

    def ctxpdf(self, x, ctx):
        x = ctx.t(x)
        r = ctx.powm1(x, self.a)
        t = ctx.power(-r, self.b-1)
        s = ctx.power(x, self.a-1)
        return self.a*self.b*s*t

    def cdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        t = ctx.powm1(x, self.a)
        return -ctx.powm1(-t, self.b)

    def sf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        t = ctx.powm1(x, self.a)
        return ctx.power(-t, self.b)

    def qtf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        t = ctx.pow1pm1(-q, 1/self.b)
        return ctx.power(-t, 1/self.a)

    def isf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        t = ctx.powm1(q, 1/self.b)
        return ctx.power(-t, 1/self.a)

    def mode(self):
        ctx = self.ctx
        a = self.a
        b = self.b
        if ((a>=1 and b>=1) and not (a==1 and b==1)):
            res = ctx.pow((a-1)/(a*b-1), 1/a)
            return res
        else:
            return ctx.nan

    def c_x(self, t):
        if self.ctx.name == "apm":
            from xlcalcnet import mpm
            ctx = mpm
        else:
            ctx = self.ctx
        def f(x):
            fx = self.ctxpdf(x, ctx) * ctx.exp(ctx.j*t*x)
            return fx
        res1 = ctx.quad(lambda x: f(x), [0, 1])
        #print('res1:', res1)
        if self.ctx.name == "apm":
            realres = ctx.real(res1)
            imagres = ctx.imag(res1)
            areal = self.ctx.t(str(realres))
            aimag = self.ctx.t(str(imagres))
            ares = areal + aimag * self.ctx.j
            return ares
        else:
            return res1

    def moments(self, k):
        ctx = self.ctx
        k = int(k)
        raw = [0] * (k+1)
        raw[0] = ctx.t(1)
        for i in range(1, k+1):
            n = ctx.t(i)
            raw[i] = self.b * ctx.beta(1 + n/self.a, self.b)
        return raw


class ctx_laplace(ctx_rv_cont):

    def __init__(self, ctx, a, b):
        self.set_ctx(ctx)

        self.set_rangeleft(-ctx.inf)
        self.set_rangeright(ctx.inf)

        self.set_supportleft(-ctx.inf)
        self.set_supportright(ctx.inf)

        self.a = ctx.t(a)
        self.b = ctx.t(b)

    def pdf(self, x):
        ctx = self.ctx
        x = ctx.convert(x)
        e = x - self.a
        if (e > 0):
            e = -e
        e /= self.b
        result = ctx.exp(e)
        result /= (2 * self.b)
        return result

    def cdf(self, x):
        ctx = self.ctx
        x = ctx.convert(x)
        if (x <= self.a):
            return ctx.exp((x - self.a) / self.b) / 2
        else:
            return 1 - ctx.exp((self.a - x) / self.b) / 2

    def sf(self, x):
        ctx = self.ctx
        x = ctx.convert(x)
        if (-x < -self.a):
            return ctx.exp((-x + self.a) / self.b) / 2
        else:
            return 1 - ctx.exp((-self.a + x) / self.b) / 2

    def qtf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        half = ctx.t("0.5")
        if q <= half:
            return self.a + self.b * ctx.log((2 * q))
        else:
            return self.a - self.b * ctx.log((2 - 2 * q))

    def isf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        half = ctx.t("0.5")
        if q <= half:
            return self.a - self.b * ctx.log((2 * q))
        else:
            return self.a + self.b * ctx.log((2 - 2 * q))

    def mode(self):
        return self.a

    def c_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        res = ctx.exp(self.a * t * ctx.j) / (1 + self.b*self.b*t*t)
        return res

    def m_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        if ctx.abs(t) >= 1/self.b: return ctx.nan
        res = ctx.exp(self.a * t) / (1 - self.b*self.b*t*t)
        return res


    def cumulants(self, k):
        ctx = self.ctx
        k = int(k)
        kappa = [0] * (k+1)
        kappa[1] = self.a
        for r in range(2, k+1, 2):
            kappa[r] = ctx.pow(self.b, r) * 2 *ctx.factorial(r-1)
        return kappa


class ctx_logistic(ctx_rv_cont):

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
        c = ctx.exp(-(x - self.a) / self.b)
        return c / (self.b * (1 + c) ** 2)

    def cdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        return 1 / (1 + ctx.exp(-(x - self.a) / self.b))

    def sf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        return 1 / (1 + ctx.exp((x - self.a) / self.b))

    def qtf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        return self.a + self.b * ctx.log(q / (1-q))

    def isf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        return self.a - self.b * ctx.log(q / (1-q))

    def mode(self):
        return self.a

    def c_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        res = ctx.exp(ctx.j * t * self.a) * (ctx.pi * self.b * t) / ctx.sinh(ctx.pi * self.b * t)
        return res

    def m_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        if ctx.abs(t) >= 1 / self.b: return ctx.nan
        res = ctx.exp(self.a*t) * ctx.beta(1 - self.b*t, 1 + self.b*t)
        return res


    def moments(self, k):
        ctx = self.ctx
        mu = self.momentscentral(k)
        mean = self.a
        raw = ctx.rawmoments_from_centralmoments_list(mu, mean)
        return raw

    def momentscentral(self, k):
        ctx = self.ctx
        k = int(k)
        mu = [ctx.t(0)] * (k+1)
        mu[0] = ctx.t(1)
        for n in range(2, k+1, 2):
            mu[n] = (self.b * ctx.pi)**n * (2**n -2) * ctx.abs(ctx.bernoulli(n))
        return mu

    def cumulants(self, k):
        ctx = self.ctx
        mu = self.momentscentral(k)
        mean = self.a
        raw = ctx.cumulants_from_centralmoments_list(mu, mean)
        return raw


class ctx_pareto(ctx_rv_cont):

    def __init__(self, ctx, k, a):
        self.set_ctx(ctx)

        self.k = ctx.t(k)
        self.a = ctx.t(a)

        self.set_rangeleft(ctx.t(0))
        self.set_rangeright(ctx.maxvalue())

        self.set_supportleft(self.k)
        self.set_supportright(ctx.maxvalue())

    def pdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        if (x < self.k): return ctx.t(0)
        else: return self.a * ctx.power(self.k, self.a) / \
                ctx.power(x, self.a + 1)

    def cdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        if (x < self.k): return ctx.t(0)
        else: return -ctx.powm1(self.k/x, self.a)

    def sf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        if (x < self.k): return ctx.t(1)
        else: return ctx.pow(self.k/x, self.a)

    def qtf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        return self.k / ((1 - q) ** (1 / self.a))

    def isf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        return self.k / (q ** (1 / self.a))


    def mode(self):
        return self.k


    def c_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        a = self.a
        ikt = ctx.j * self.k * t
        res = a * ctx.pow(-ikt, a) * ctx.gamma_upper(-a, -ikt)
        return res


    def m_x(self, t):
        ctx = self.ctx
        return ctx.nan

    def k_x(self, t):
        ctx = self.ctx
        return ctx.nan


    def moments(self, k):
        ctx = self.ctx
        raw = [ctx.t(0)] * (k+1)
        raw[0] = ctx.t(1)
        for r in range(1, k+1):
            if self.a <= r:
                raw[r] = ctx.nan
            else: raw[r] = self.a * k**r / (self.a - r)
        return raw


class ctx_rayleigh(ctx_rv_cont):

    def __init__(self, ctx, b):
        self.set_ctx(ctx)

        self.set_rangeleft(ctx.t(0))
        self.set_rangeright(ctx.inf)

        self.set_supportleft(ctx.t(0))
        self.set_supportright(ctx.maxvalue())

        self.b = ctx.t(b)

    def pdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        s2 = self.b * self.b
        return x * (ctx.exp(-(x * x) / (2 * s2))) / s2

    def cdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        return -ctx.expm1(-x * x / (2 * self.b * self.b))

    def sf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        return ctx.exp(-(x * x) / (2 * self.b * self.b))

    def qtf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        return self.b * ctx.sqrt(-2 * ctx.log1p(-q))

    def isf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        return self.b * ctx.sqrt(-2 * ctx.log(q))

    def mode(self):
        return self.b



    def c_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        b = self.b
        res = 1 - b * t * ctx.exp(-b*b * t*t/2) * ctx.sqrt(ctx.pi/2) \
            * (ctx.erfi(b*t/ctx.sqrt(2)) - ctx.j)
        return res




    def m_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        b = self.b
        res = 1 + b*t*ctx.exp(b*b*t*t/2) * ctx.sqrt(ctx.pi/2) \
            * (ctx.erf(b*t/ctx.sqrt(2)) +1)
        return res



    def moments(self, k):
        ctx = self.ctx
        raw = [ctx.t(0)] * (k+1)
        raw[0] = ctx.t(1)
        for r in range(1, k+1):
            raw[r] = (self.b)**r * 2**(ctx.t(r)/2) * ctx.gamma(1 + r/2)
        return raw


class ctx_triangular(ctx_rv_cont):

    def __init__(self, ctx, a, c, b):
        self.set_ctx(ctx)

        self.a = ctx.t(a)
        self.b = ctx.t(b)
        self.c = ctx.t(c)

        self.set_rangeleft(ctx.lowestvalue())
        self.set_rangeright(ctx.maxvalue())

        self.set_supportleft(self.a)
        self.set_supportright(self.b)


    def pdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        if x<self.a: return ctx.zero
        if x>self.b: return ctx.zero
        if x==self.c: return 2/(self.b-self.a)
        if (self.a<=x) and (x<self.c):
            return 2*(x-self.a) / ((self.b-self.a) * (self.c-self.a))
        if (self.c<x) and (x<=self.b):
            return 2*(self.b-x)/((self.b-self.a)*(self.b-self.c))

    def cdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        if x<self.a: return ctx.zero
        if x>self.b: return ctx.one
        if (self.a<=x) and (x<=self.c):
            return (x-self.a)*(x-self.a)/((self.b-self.a)*(self.c-self.a))
        if (self.c<x) and (x<=self.b):
            return 1-(self.b-x)*(self.b-x)/((self.b-self.a)*(self.b-self.c))

    def sf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        if x<self.a: return ctx.one
        if x>self.b: return ctx.zero
        if (self.a<=x) and (x<=self.c):
            return 1-(x-self.a)*(x-self.a)/((self.b-self.a)*(self.c-self.a))
        if (self.c<x) and (x<=self.b):
            return (self.b-x)*(self.b-x)/((self.b-self.a)*(self.b-self.c))

    def qtf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        y = q
        if y<(self.c-self.a)/(self.b-self.a):
            return self.a + ctx.sqrt((self.b-self.a)*(self.c-self.a)*y)
        if y==(self.c-self.a)/(self.b-self.a):
            return self.c
        if y>(self.c-self.a)/(self.b-self.a):
            return self.b-ctx.sqrt((self.b-self.a)*(self.b-self.c)*(1-y))

    def isf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        y = q
        y=1-y
        if y<(self.c-self.a)/(self.b-self.a):
            return self.a + ctx.sqrt((self.b-self.a)*(self.c-self.a)*y)
        if y==(self.c-self.a)/(self.b-self.a):
            return self.c
        if y>(self.c-self.a)/(self.b-self.a):
            return self.b-ctx.sqrt((self.b-self.a)*(self.b-self.c)*(1-y))

    def mode(self):
        return self.ctx.t(self.c)



    def c_x(self, t):
        ctx = self.ctx
        a = self.a
        b = self.b
        c = self.c
        exp = ctx.exp
        t = ctx.t(t)
        if (t==ctx.t(0)): return ctx.t(1)
        it = t * ctx.j

        res1 = (b - c) * exp(it*a) - (b - a) * exp(it*c) + (c - a) * exp(it*b)
        res2 = t*t * (b - c) * (b - a) * (c - a)
        res3 = -2 * res1 / res2
        return res3


    def moments(self, k):
        ctx = self.ctx
        raw = [ctx.t(0)] * (k+1)
        raw[0] = ctx.t(1)
        for n in range(1, k+1):
            res1 = ((self.b**(n+2) - self.c**(n+2))) / (self.b - self.c)
            res2 = ((self.c**(n+2) - self.a**(n+2))) / (self.c - self.a)
            res3 = 2 / ((n+1) * (n+2) * (self.b - self.a))
            raw[n] = res3 * (res1 -res2)
        return raw


class ctx_uniform(ctx_rv_cont):

    def __init__(self, ctx, a, b):
        self.set_ctx(ctx)

        self.a = ctx.t(a)
        self.b = ctx.t(b)

        self.set_rangeleft(ctx.lowestvalue())
        self.set_rangeright(ctx.maxvalue())

        self.set_supportleft(self.a)
        self.set_supportright(self.b)

    def pdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        if ((x < self.a) or (x > self.b)):
            return ctx.t(0)
        else:
            return 1 / (self.b - self.a)

    def cdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        if ((x < self.a) or (x > self.b)):
            if (x < self.a):
                cdf1 = ctx.t(0)
            else:
                cdf1 = ctx.t(1)
        else:
            cdf1 = (x - self.a) / (self.b - self.a)
        return cdf1

    def sf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        if ((x < self.a) or (x > self.b)):
            if (x < self.a):
                cdf2 = ctx.t(1)
            else:
                cdf2 = ctx.t(0)
        else:
            cdf2 = (self.b - x) / (self.b - self.a)
        return cdf2

    def qtf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        if ((q == ctx.t(0)) or (q == ctx.t(1))):
            if (q == ctx.t(0)):
                icdf1 = self.a
            else:
                icdf1 = self.b
        else:
            icdf1 = q * (self.b - self.a) + self.a
        return icdf1

    def isf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        if ((q == ctx.t(0)) or (q == ctx.t(1))):
            if (q == ctx.t(0)):
                icdf2 = self.b
            else:
                icdf2 = self.a
        else:
            icdf2 = (1 - q) * (self.b - self.a) + self.a
        return icdf2

    def mode(self):
        return self.a

    def c_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        if (t==ctx.t(0)): return ctx.t(1)
        it = t * ctx.j
        res = (ctx.exp(it*self.b) - ctx.exp(it*self.a)) / (it*(self.b - self.a))
        return res

    def m_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        if (t==ctx.t(0)): return ctx.t(1)
        res = (ctx.exp(t*self.b) - ctx.exp(t*self.a)) / (t*(self.b - self.a))
        return res

    def moments(self, k):
        ctx = self.ctx
        raw = [ctx.t(0)] * (k+1)
        raw[0] = ctx.t(1)
        for n in range(1, k+1):
            raw[n] = (self.b**(n+1) - self.a**(n+1)) / ((n+1)*(self.b-self.a))
        return raw


class ctx_weibull(ctx_rv_cont):

    def __init__(self, ctx, a, b):
        self.set_ctx(ctx)

        self.set_rangeleft(ctx.t(0))
        self.set_rangeright(ctx.maxvalue())

        self.set_supportleft(ctx.minposvalue())
        self.set_supportright(ctx.maxvalue())

        self._a = a
        self._b = b

        self.a = ctx.t(a)
        self.b = ctx.t(b)

    def pdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        result = ctx.exp(-ctx.power(x / self.b, self.a))
        result *= ctx.power(x / self.b, self.a - 1) * self.a / self.b
        return result


    def ctxpdf(self, x, ctx):
        x = ctx.t(x)
        a = ctx.t(self._a)
        b = ctx.t(self._b)
        result = ctx.exp(-ctx.power(x / b, a))
        result *= ctx.power(x / b, a - 1) * a / b
        return result


    def cdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        return -ctx.expm1(-ctx.power(x / self.b, self.a))

    def sf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        return ctx.exp(-ctx.power(x / self.b, self.a))

    def qtf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        return self.b * ctx.power(-ctx.log1p(-q), 1 / self.a)

    def isf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        return self.b * ctx.power(-ctx.log(q), 1 / self.a)

    def mode(self):
        ctx = self.ctx
        return self.b * pow(((self.a-1) / self.a), 1/self.a)


    def c_x(self, t):
        if self.ctx.name == "apm":
            from xlcalcnet import mpm
            ctx = mpm
        else:
            ctx = self.ctx
        t = ctx.t(t)
        # note: the power series given in wikipedia converges absolutely only for a = k > 1
        def f(x):
            fx = self.ctxpdf(x, ctx) * ctx.exp(ctx.j*t*x)
            return fx
        res1 = ctx.quad(lambda x: f(x), [0, ctx.inf])
        #print('res1:', res1)
        if self.ctx.name == "apm":
            realres = ctx.real(res1)
            imagres = ctx.imag(res1)
            areal = self.ctx.t(str(realres))
            aimag = self.ctx.t(str(imagres))
            ares = areal + aimag * self.ctx.j
            return ares
        else:
            return res1


    def m_x(self, t):
        if self.ctx.name == "apm":
            from xlcalcnet import mpm
            ctx = mpm
        else:
            ctx = self.ctx
        t = ctx.t(t)
        # note: the power series given in wikipedia converges absolutely only for a = k > 1
        def f(x):
            p = self.ctxpdf(x, ctx)
            if (p < 100 * ctx.minposvalue()) or (t*x > 1000): fx = ctx.t(0)
            else: fx = p * ctx.exp(t*x)
            #print('x:', x, 'f(x)',  fx)
            return fx
        res1 = ctx.quad(lambda x: f(x), [0, ctx.inf])
        #print('res1:', res1)
        if self.ctx.name == "apm":
            realres = ctx.real(res1)
            areal = self.ctx.t(str(realres))
            return areal
        else:
            return res1


    def moments(self, k):
        ctx = self.ctx
        raw = [ctx.t(0)] * (k+1)
        raw[0] = ctx.t(1)
        for r in range(1, k+1):
            raw[r] = (self.b)**r * ctx.gamma(1 + r/self.a)
        return raw




