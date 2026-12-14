# -*- coding: utf-8 -*-
"""
@author: DH
"""



from xlcalcnet.dist_base import ctx_rv_cont


# %% 21 Closed form distributions, based on the incomplete gamma function



class ctx_chi(ctx_rv_cont):

    def __init__(self, ctx, nu):
        self.set_ctx(ctx)

        self.set_rangeleft(0)
        self.set_rangeright(ctx.inf)

        self.set_supportleft(0)
        self.set_supportright(ctx.inf)

        self.nu = ctx.t(nu)

    def pdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        return 2*x*ctx_chi2(ctx, self.nu).pdf(x*x)


    def cdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        return ctx_chi2(ctx, self.nu).cdf(x*x)



    def sf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        return ctx_chi2(ctx, self.nu).sf(x*x)



    def qtf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        return ctx.sqrt(ctx_chi2(ctx, self.nu).qtf(q))



    def isf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        return ctx.sqrt(ctx_chi2(ctx, self.nu).isf(q))

    def mode(self):
        ctx = self.ctx
        nu = ctx.t(self.nu)
        if nu>=1: return ctx.sqrt(nu-1)
        else: return ctx.nan

    def c_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        k = self.nu
        res1 = ctx.hyperg_1f1(k/2, ctx.t(0.5), -t*t/2)
        res2 = ctx.j*t * ctx.sqrt(2) * ctx.gamma((k+1)/2) / ctx.gamma(k/2)
        res3 = ctx.hyperg_1f1((k+1)/2, ctx.t(1.5), -t*t/2)
        res = res1 + res2 * res3
        return res


    def m_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        k = self.nu
        res1 = ctx.hyperg_1f1(k/2, ctx.t(0.5), t*t/2)
        res2 = t * ctx.sqrt(2) * ctx.gamma((k+1)/2) / ctx.gamma(k/2)
        res3 = ctx.hyperg_1f1((k+1)/2, ctx.t(1.5), t*t/2)
        res = res1 + res2 * res3
        return res


    def moments(self, k):
        ctx = self.ctx
        nu = ctx.t(self.nu)
        k = int(k)
        raw = [0] * (k+1)
        raw[0] = ctx.t(1)
        for i in range(1, k+1):
            j = ctx.t(i)
            raw[i] = (2**(j/2)) * ctx.gamma((nu+j)/2) / ctx.gamma(nu/2)
        return raw






#  Central 𝜒2 distribution, cdf (integer degrees of freedom)

def chi2_cohen_cdf(self, ctx, x, nu):
    # Algorithm by Cohen
    k = int(nu) % 2
    nu = ctx.t(nu)
    x = ctx.t(x)
    c = -ctx.exp(-x / 2)
    f = ctx.t(1)
    if k != 0:
        c = c * ctx.sqrt(2 * x / ctx.pi)  # c=ndens(x)
        f = 1 - 2 * ctx.ndis(-ctx.sqrt(x))
    k = k + 2
    i = k
    while i <= nu:
        f = f + c
        c = c * x / i
        i = i + 2
    return f


class ctx_chi2(ctx_rv_cont):
    r"""
    The **ctx_chisquare** class implements a central chi-square distribution with
    **nu** degrees of freedom.
    """

    def __init__(self, ctx, nu):
        self.set_ctx(ctx)
        self.nu = ctx.t(nu)

        self.set_rangeleft(0)
        self.set_rangeright(ctx.inf)

        self.set_supportleft(0)
        self.set_supportright(ctx.maxvalue())

    def pdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        b = self.nu/2
        m = x/2
        if (m <= 0): return ctx.t(0)
        else: return ctx.exp(ctx.log(m) * (b-1) - ctx.loggamma(b)-m)/2

    def cdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        b = self.nu/2
        m = x/2
        return ctx.gamma_p(b, m)

    def sf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        b = self.nu/2
        m = x/2
        return ctx.gamma_q(b, m)

    def qtf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        b = self.nu/2
        return 2*ctx.gamma_p_inv(b, q)

    def isf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        b = self.nu/2
        return 2*ctx.gamma_q_inv(b, q)


    def mode(self):
        ctx = self.ctx
        if self.nu > 2: return self.nu-2
        else: return 0


    def median(self):
        ctx = self.ctx
        return self.qtf(0.5)


    def mean(self):
        ctx = self.ctx
        return self.nu


    def variance(self):
        ctx = self.ctx
        return 2 * self.nu


    def stdev(self):
        ctx = self.ctx
        return ctx.sqrt(self.variance())


    def skewness(self):
        ctx = self.ctx
        return ctx.sqrt(8 / self.nu)


    def kurtosis(self):
        ctx = self.ctx
        return self.kurtosis_excess() + 3


    def kurtosis_excess(self):
        ctx = self.ctx
        return 12 / self.nu


    def c_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        return (1 - 2*ctx.j*t)**(-self.nu/2)


    def m_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        return (1 - 2*t)**(-self.nu/2)


    def k_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        return -self.nu/2 * ctx.log(1-2*t)


    def moments(self, k):
        ctx = self.ctx
        nu = ctx.t(self.nu)
        k = int(k)
        raw = [0] * (k+1)
        raw[0] = ctx.t(1)
        for i in range(1, k+1):
            m = ctx.t(i)
            raw[i] = (2**m) * ctx.gamma(m+nu/2) / ctx.gamma(nu/2)
        return raw


    def cumulants(self, k):
        ctx = self.ctx
        nu = ctx.t(self.nu)
        k = int(k)
        kappa = [0] * (k+1)
        kappa[0] = ctx.t(0)
        kappa[1] = nu
        for r in range(2, k+1):
            kappa[r] = 2**(r-1) * ctx.factorial(r-1) * nu
        return kappa


    def saddleppoint(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        return 1 - self.nu/x




class ctx_gamma(ctx_rv_cont):

    def __init__(self, ctx, a, b):
        self.set_ctx(ctx)
        self.a = ctx.t(a) # alpha -> a
        self.b = ctx.t(b) # theta -> b

        self.set_rangeleft(0)
        self.set_rangeright(ctx.maxvalue())

        self.set_supportleft(ctx.minposvalue())
        self.set_supportright(ctx.maxvalue())

    def pdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        s = ctx.exp(-x/self.b) * ctx.power(x, self.a-1)
        t = ctx.gamma(self.a) * ctx.power(self.b, self.a)
        return s / t

    def cdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        return ctx.gamma_p(self.a, x/self.b)

    def sf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        return ctx.gamma_q(self.a, x/self.b)

    def qtf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        return self.b * ctx.gamma_p_inv(self.a, q)

    def isf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        return self.b * ctx.gamma_q_inv(self.a, q)

    def mode(self):
        ctx = self.ctx
        if self.a >= 1: return (self.a-1)* self.b
        else: return ctx.t(0)

    def c_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        return ctx.pow(1 - self.b * ctx.j * t, -self.a)

    def m_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        return ctx.pow(1 - self.b * t, -self.a)


    def moments(self, k):
        ctx = self.ctx
        k = int(k)
        raw = [0] * (k+1)
        raw[0] = ctx.t(1)
        for i in range(1, k+1):
            r = ctx.t(i)
            raw[i] = self.b**r * ctx.gamma(self.a+r) / ctx.gamma(self.a)
        return raw






class ctx_inverse_chi2(ctx_rv_cont):

    def __init__(self, ctx, a, b):
        self.set_ctx(ctx)

        self.a = ctx.t(a) # nu -> a
        self.b = ctx.t(b) # tau^2 -> b

        self.set_rangeleft(0)
        self.set_rangeright(ctx.maxvalue())

        self.set_supportleft(0)
        self.set_supportright(ctx.maxvalue())


    def pdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        a = self.a
        b = self.b
        s = ctx.exp(-a*b/(2*x)) * ctx.power(b*a/2, a/2)
        t = ctx.pow(x, 1+a/2) * ctx.gamma(a/2)
        return s / t

    def cdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        a = self.a
        b = self.b
        return ctx.gamma_q(a/2, a*b/(2*x))

    def sf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        a = self.a
        b = self.b
        return ctx.gamma_p(a/2, a*b/(2*x))

    def qtf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        a = self.a
        b = self.b
        return ctx.t(0.5)*a*b / ctx.gamma_q_inv(a/2, q)

    def isf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        a = self.a
        b = self.b
        return ctx.t(0.5)*a*b / ctx.gamma_p_inv(a/2, q)

    def mode(self):
        ctx = self.ctx
        return self.a * self.b / (self.a + 2)


    def c_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        a = self.a
        b = self.b
        res1 = 2 * pow(-ctx.j * b * a * t / 2, a/4) / ctx.gamma(a/2)
        res2 = ctx.bessel_kv(a/2, ctx.sqrt(-2 * ctx.j * b * a * t))
        res = res1 * res2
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
        a = self.a
        b = self.b
        raw = [0] * (k+1)
        raw[0] = ctx.t(1)
        for i in range(1, k+1):
            n = ctx.t(i)
            if self.a > n:
                raw[i] = (a*b/2)**n * ctx.gamma(a/2-n) / ctx.gamma(a/2)
            else: raw[i] = ctx.nan
        return raw



class ctx_inverse_gamma(ctx_rv_cont):

    def __init__(self, ctx, a, b):
        self.set_ctx(ctx)
        self.a = ctx.t(a)
        self.b = ctx.t(b)

        self.set_rangeleft(ctx.t(0))
        self.set_rangeright(ctx.maxvalue())

        self.set_supportleft(ctx.t(0))
        self.set_supportright(ctx.maxvalue())

    def pdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        s = ctx.exp(-self.b/x) * ctx.power(self.b/x, self.a)
        t = x * ctx.gamma(self.a)
        return s / t

    def cdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        return ctx.gamma_q(self.a, self.b/x)

    def sf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        return ctx.gamma_p(self.a, self.b/x)

    def qtf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        return self.b / ctx.gamma_q_inv(self.a, q)

    def isf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        return self.b / ctx.gamma_p_inv(self.a, q)

    def mode(self):
        ctx = self.ctx
        return self.b / (self.a + 1)


    def c_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        a = self.a
        b = self.b
        res1 = 2 * pow(-ctx.j * b * t, a/2) / ctx.gamma(a)
        res2 = ctx.bessel_kv(a, ctx.sqrt(-4 * ctx.j * b * t))
        res = res1 * res2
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
        for i in range(1, k+1):
            n = ctx.t(i)
            if self.a > n:
                raw[i] = self.b**n * ctx.gamma(self.a-n) / ctx.gamma(self.a)
            else: raw[i] = ctx.nan
        return raw


class ctx_maxwell(ctx_rv_cont):

    def __init__(self, ctx, a):
        self.set_ctx(ctx)
        self.a = ctx.t(a)

        self.set_rangeleft(0)
        self.set_rangeright(ctx.inf)

        self.set_supportleft(0)
        self.set_supportright(ctx.maxvalue())

    def pdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        s = ctx.sqrt(2 / ctx.pi)
        t = (x*x) / (self.a*self.a*self.a)
        u = ctx.exp(-(x*x)/(2*self.a*self.a))
        return s * t * u

    def cdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        n = ctx.convert("1.5")
        t = (x*x)/(2*self.a*self.a)
        return ctx.gamma_p(n, t)

    def sf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        n = ctx.convert("1.5")
        t = (x*x)/(2*self.a*self.a)
        return ctx.gamma_q(n, t)

    def qtf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        n = ctx.convert("1.5")
        return self.a * ctx.sqrt(2*ctx.gamma_p_inv(n, q))

    def isf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        n = ctx.convert("1.5")
        return self.a * ctx.sqrt(2*ctx.gamma_q_inv(n, q))

    def mode(self):
        ctx = self.ctx
        return ctx.sqrt(2) * self.a


    def c_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        a = self.a
        res1 = (1 - a*a*t*t) * ctx.exp(-a*a*t*t/2)
        res2 = 1 + ctx.j * ctx.erfi(a*t/ctx.sqrt(2))
        res3 = ctx.j * a*t * ctx.sqrt(2/ctx.pi)
        res = res1 * res2 + res3
        return res


    def m_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        a = self.a
        res1 = 2*(1 + a*a*t*t) * ctx.exp(a*a*t*t/2) * ctx.ndis(a*t)
        res2 = a*t * ctx.sqrt(2/ctx.pi)
        res = res1 + res2
        return res


    def moments(self, k):
        ctx = self.ctx
        a = ctx.t(self.a)
        k = int(k)
        raw = [0] * (k+1)
        raw[0] = ctx.t(1)
        for i in range(1, k+1):
            n = ctx.t(i)
            raw[i] = (2**(1+n/2)) * ctx.pow(a, n) * ctx.gamma((n+3)/2) / ctx.sqrt(ctx.pi)
            raw[i] = ctx.t(raw[i])
        return raw






class ctx_nakagami(ctx_rv_cont):

    def __init__(self, ctx, m, w):
        self.set_ctx(ctx)
        self.m = ctx.t(m)
        self.w = ctx.t(w)

        self.set_rangeleft(ctx.minposvalue())
        self.set_rangeright(ctx.inf)

        self.set_supportleft(ctx.minposvalue())
        self.set_supportright(ctx.maxvalue())

    def pdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        s = ctx.exp(-self.m*x*x/self.w) * \
            2 * ctx.power(self.m, self.m) * ctx.power(x, 2*self.m-1)
        t = ctx.gamma(self.m) * ctx.power(self.w, self.m)
        return s / t

    def cdf(self, x):
        ctx = self.ctx
        x = ctx.t(x)
        return ctx.gamma_p(self.m, self.m*x*x/self.w)

    def sf(self, x):
        ctx = self.ctx
        ctx = self.ctx
        x = ctx.t(x)
        return ctx.gamma_q(self.m, self.m*x*x/self.w)

    def qtf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        return ctx.sqrt((self.w/self.m) * \
               ctx.gamma_p_inv(self.m, q))

    def isf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        return ctx.sqrt((self.w/self.m) * \
               ctx.gamma_q_inv(self.m, q))

    def mode(self):
        ctx = self.ctx
        m = self.m
        w = self.w
        res = ctx.sqrt(((2*m-1)*w) / (2*m))
        return res


    def c_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        m = self.m
        w = self.w
        res1 = ctx.gamma(2*m) / (2**(m-1) * ctx.gamma(m)) * ctx.exp(-w*t*t/(8*m))
        res2 = ctx.pcfd(-2*m, -ctx.j * t * ctx.sqrt(w/(2*m)))
        res = res1 * res2
        return res



    def m_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        m = self.m
        w = self.w
        res1 = ctx.gamma(2*m) / (2**(m-1) * ctx.gamma(m)) * ctx.exp(w*t*t/(8*m))
        res2 = ctx.pcfd(-2*m, -t * ctx.sqrt(w/(2*m)))
        res = res1 * res2
        return res



    def moments(self, k):
        ctx = self.ctx
        m = self.m
        w = self.w
        k = int(k)
        raw = [0] * (k+1)
        raw[0] = ctx.t(1)
        for i in range(1, k+1):
            r = ctx.t(i)
            raw[i] = ctx.pow(w/m, r/2) * ctx.gamma(m+r/2) / ctx.gamma(m)
            raw[i] = ctx.t(raw[i])
        return raw




