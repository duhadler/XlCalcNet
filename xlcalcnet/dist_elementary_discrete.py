# -*- coding: utf-8 -*-
"""
@author: DH
"""



from xlcalcnet.dist_base import ctx_rv_discrete


# %% 29 Discrete (lattice) distributions related to (stratified) rank tests



class ctx_bernoulli(ctx_rv_discrete):

    def __init__(self, ctx, p):
        self.set_ctx(ctx)
        self.n = int(1)
        self.p = ctx.t(p)

        self.set_rangeleft(ctx.t(0))
        self.set_rangeright(ctx.t(1))

        self.set_supportleft(ctx.t(0))
        self.set_supportright(ctx.t(1))

    def pmf(self, k):
        ctx = self.ctx
        k = ctx.t(k)
        if (k==0): return 1-self.p
        else: return self.p

##    def pmf_vector(self, count):
##        ctx = self.ctx
##        pmfvec = ctx.matrix(self.n+1, 1)
##        for k in range(0, self.n+1):
##            pmfvec[k] = self.pmf(k)
##        return pmfvec


    def cdf(self, k):
        ctx = self.ctx
        if (k<0): return ctx.t(0)
        if (k<1): return 1-self.p
        else: return ctx.t(1)

    def sf(self, k):
        return 1 - self.cdf(k)


    def qtf(self, q):
        from xlcalcnet import qreal
        ctx = self.ctx
        q = ctx.t(q)
        if ctx.name == 'apm':
            qs = q.mid().str(radius=False)
            ps = self.p.mid().str(radius=False)
        else:
            qs = str(q)
            ps = str(self.p)
        dist = qreal.dist_bernoulli(ps)
        res = dist.qtf(qs)
        return self.ctx.t(str(res))


    def isf(self, q):
        from xlcalcnet import qreal
        ctx = self.ctx
        q = ctx.t(q)
        if ctx.name == 'apm':
            qs = q.mid().str(radius=False)
            ps = self.p.mid().str(radius=False)
        else:
            qs = str(q)
            ps = str(self.p)
        dist = qreal.dist_bernoulli(ps)
        res = dist.isf(qs)
        return self.ctx.t(str(res))


    def mode(self):
        from xlcalcnet import qreal
        ctx = self.ctx
        if ctx.name == 'apm':
            ps = self.p.mid().str(radius=False)
        else:
            ps = str(self.p)
        dist = qreal.dist_bernoulli(ps)
        res = dist.mode()
        return self.ctx.t(str(res))


    def c_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        q = 1-self.p
        return q + self.p * ctx.exp(ctx.j * t)

    def m_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        q = 1-self.p
        return q + self.p * ctx.exp(t)


    def moments(self, k):
        ctx = self.ctx
        k = int(k)
        raw = [self.p] * (k+1)
        raw[0] = ctx.t(1)
        return raw



class ctx_geometric(ctx_rv_discrete):

    def __init__(self, ctx, p):
        self.set_ctx(ctx)
        self.p = ctx.t(p)

        self.set_rangeleft(0)
        self.set_rangeright(ctx.maxvalue())

        self.set_supportleft(0)
        self.set_supportright(ctx.maxvalue())

    def pmf(self, k):
        ctx = self.ctx
        k = ctx.t(k)
        return self.p * ctx.exp(k * ctx.log1p(-self.p))

    def cdf(self, k):
        ctx = self.ctx
        k = ctx.t(k)
        return -ctx.expm1(ctx.log1p(-self.p) * (k + 1))

    def sf(self, k):
        ctx = self.ctx
        k = ctx.t(k)
        return ctx.exp(ctx.log1p(-self.p) * (k + 1))


    def qtf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        res = ctx.log1p(-q) / ctx.log1p(-self.p) - 1
        if res < 0: res = ctx.t(0)
        return res

    def isf(self, q):
        ctx = self.ctx
        q = ctx.t(q)
        res =  ctx.log(q) / ctx.log1p(-self.p) - 1
        if res < 0: res = ctx.t(0)
        return res


    def mode(self):
        return self.ctx.t(0)

    def c_x(self, t):
        ctx = self.ctx
        p = self.p
        t = ctx.t(t)
        return p / ( 1-(1-p) * ctx.exp(ctx.j * t) )

    def m_x(self, t):
        ctx = self.ctx
        p = self.p
        t = ctx.t(t)
        return p / ( 1-(1-p) * ctx.exp(t) )  # for t < -log(1-p)


    def moments(self, k):
        ctx = self.ctx
        p = self.p
        k = int(k)
        raw = [0] * (k+1)
        raw[0] = ctx.t(1)
        for n in range(1, k+1):
            raw[n] = p * ctx.polylog(-n, 1-p)
        return raw




class ctx_poisson(ctx_rv_discrete):

    def __init__(self, ctx, mu):
        self.set_ctx(ctx)
        self.mu = ctx.t(mu)

        self.set_rangeleft(0)
        self.set_rangeright(ctx.maxvalue())

        self.set_supportleft(0)
        self.set_supportright(ctx.maxvalue())

    def pmf(self, k):
        ctx = self.ctx
        k = ctx.t(k)
        return ctx.exp(-self.mu)*ctx.power(self.mu, k)/ctx.gamma(k+1)

    def pmf_vector(self, count):
        ctx = self.ctx
        pmfvec = ctx.matrix(count+1, 1)
        for k in range(0, count+1):
            pmfvec[k] = self.pmf(k)
        return pmfvec


    def cdf(self, k):
        ctx = self.ctx
        k = ctx.t(k)
        return ctx.gamma_q(k+1, self.mu)

    def sf(self, k):
        ctx = self.ctx
        k = ctx.t(k)
        return ctx.gamma_p(k+1, self.mu)



    def qtf(self, q):
        from xlcalcnet import qreal
        ctx = self.ctx
        q = ctx.t(q)
        if ctx.name == 'apm':
            qs = q.mid().str(radius=False)
            mu_s = self.mu.mid().str(radius=False)
        else:
            qs = str(q)
            mu_s = str(self.mu)
        dist = qreal.dist_poisson(mu_s)
        res = dist.qtf(qs)
        return self.ctx.t(str(res))




    def isf(self, q):
        from xlcalcnet import qreal
        ctx = self.ctx
        q = ctx.t(q)
        if ctx.name == 'apm':
            qs = q.mid().str(radius=False)
            mu_s = self.mu.mid().str(radius=False)
        else:
            qs = str(q)
            mu_s = str(self.mu)
        dist = qreal.dist_poisson(mu_s)
        res = dist.isf(qs)
        return self.ctx.t(str(res))


    def mode(self):
        from xlcalcnet import qreal
        ctx = self.ctx
        if ctx.name == 'apm':
            mu_s = self.mu.mid().str(radius=False)
        else:
            mu_s = str(self.mu)
        dist = qreal.dist_poisson(mu_s)
        res = dist.mode()
        return self.ctx.t(str(res))


    def c_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        return ctx.exp( self.mu * ctx.exp(t * ctx.j) -1 )

    def m_x(self, t):
        ctx = self.ctx
        t = ctx.t(t)
        return ctx.exp( self.mu * ctx.exp(t) -1 )


    def cumulants(self, k):
        ctx = self.ctx
        k = int(k)
        kappa = [self.mu] * (k+1)
        kappa[0] = ctx.t(0)
        return kappa




class ctx_binomial(ctx_rv_discrete):

    def __init__(self, ctx, n, p):
        self.set_ctx(ctx)
        self.n = int(n)
        self.p = ctx.t(p)

        self.set_rangeleft(0)
        self.set_rangeright(ctx.t(n))

        self.set_supportleft(0)
        self.set_supportright(ctx.t(n))

    def pmf(self, k):
        ctx = self.ctx
        k = ctx.t(k)
        return ctx.ibeta_prime(k + 1, self.n - k + 1, self.p) / \
            (self.n + 1)

##    def pmf_vector(self, count):
##        ctx = self.ctx
##        pmfvec = ctx.matrix(self.n+1, 1)
##        for k in range(0, self.n+1):
##            pmfvec[k] = self.pmf(k)
##        return pmfvec


    def cdf(self, k):
        ctx = self.ctx
        k = ctx.t(k)
        return ctx.ibetac(k + 1, self.n - k, self.p)

    def sf(self, k):
        ctx = self.ctx
        k = ctx.t(k)
        return ctx.ibeta(k + 1, self.n - k, self.p)

    def qtf(self, q):
        from xlcalcnet import qreal
        ctx = self.ctx
        q = ctx.t(q)
        if ctx.name == 'apm':
            qs = q.mid().str(radius=False)
            ps = self.p.mid().str(radius=False)
        else:
            qs = str(q)
            ps = str(self.p)
        dist = qreal.dist_binomial(self.n, ps)
        res = dist.qtf(qs)
        return self.ctx.t(str(res))

    def isf(self, q):
        from xlcalcnet import qreal
        ctx = self.ctx
        q = ctx.t(q)
        if ctx.name == 'apm':
            qs = q.mid().str(radius=False)
            ps = self.p.mid().str(radius=False)
        else:
            qs = str(q)
            ps = str(self.p)
        dist = qreal.dist_binomial(self.n, ps)
        res = dist.isf(qs)
        return self.ctx.t(str(res))

    def mode(self):
        from xlcalcnet import qreal
        ctx = self.ctx
        if ctx.name == 'apm':
            ps = self.p.mid().str(radius=False)
        else:
            ps = str(self.p)
        dist = qreal.dist_binomial(self.n, ps)
        res = dist.mode()
        return self.ctx.t(str(res))


    def median(self):
        from xlcalcnet import qreal
        ctx = self.ctx
        if ctx.name == 'apm':
            ps = self.p.mid().str(radius=False)
        else:
            ps = str(self.p)
        dist = qreal.dist_binomial(self.n, ps)
        res = dist.median()
        return self.ctx.t(str(res))



    def c_x(self, t):
        ctx = self.ctx
        p = self.p
        q = 1-p
        t = ctx.t(t)
        return ctx.pow(q + p * ctx.exp(t * ctx.j), self.n)

    def m_x(self, t):
        ctx = self.ctx
        p = self.p
        q = 1-p
        t = ctx.t(t)
        return ctx.pow(q + p * ctx.exp(t), self.n)

    def mean(self):
        n = self.n
        p = self.p
        return n * p

    def moments(self, k):
        ctx = self.ctx
        mu = self.momentscentral(k)
        raw = ctx.rawmoments_from_centralmoments_list(mu, self.mean())
        return raw

    def momentscentral(self, k):
        ctx = self.ctx
        k = int(k)
        n = self.n
        p = self.p
        mu = [ctx.t(0)] * (k+1)
        mu[0] = ctx.t(1)
        mu[1] = ctx.t(0)
        if k==1: return mu
        mu[2] = n*p*(1-p)
        if k==2: return mu
        for r in range(3, k+1):
            sum1 = 0
            sum2 = 0
            for i in range(r-1):
                bk = ctx.binomial(r-1, i)
                sum1 += bk * mu[i]
                sum2 += bk * mu[i+1]
            mu[r] = mu[2] * sum1 - p * sum2
        return mu

    def cumulants(self, k):
        ctx = self.ctx
        mu = self.momentscentral(k)
        kappa = ctx.cumulants_from_centralmoments_list(mu, self.mean())
        return kappa




class ctx_negative_binomial(ctx_rv_discrete):

    def __init__(self, ctx, r, p):
        self.set_ctx(ctx)
        self.r = ctx.t(r)
        self.p = ctx.t(p)

        self.set_rangeleft(ctx.t(0))
        self.set_rangeright(ctx.maxvalue())

        self.set_supportleft(ctx.t(0))
        self.set_supportright(ctx.maxvalue())

    def pmf(self, k):
        ctx = self.ctx
        k = ctx.t(k)
        return (self.p / (self.r + k)) * ctx.ibeta_prime( \
            self.r, (k + 1), self.p)

##    def pmf_vector(self, count):
##        ctx = self.ctx
##        pmfvec = ctx.matrix(count+1, 1)
##        for k in range(0, count+1):
##            pmfvec[k] = self.pmf(k)
##        return pmfvec

    def cdf(self, k):
        ctx = self.ctx
        k = ctx.t(k)
        return ctx.ibeta(self.r, (k + 1), self.p)

    def sf(self, k):
        ctx = self.ctx
        k = ctx.t(k)
        return ctx.ibetac(self.r, (k + 1), self.p)



    def qtf(self, q):
        from xlcalcnet import qreal
        ctx = self.ctx
        q = ctx.t(q)
        if ctx.name == 'apm':
            qs = q.mid().str(radius=False)
            rs = self.r.mid().str(radius=False)
            ps = self.p.mid().str(radius=False)
        else:
            qs = str(q)
            rs = str(self.r)
            ps = str(self.p)
        dist = qreal.dist_negbinomial(rs, ps)
        res = dist.qtf(qs)
        return self.ctx.t(str(res))

    def isf(self, q):
        from xlcalcnet import qreal
        ctx = self.ctx
        q = ctx.t(q)
        if ctx.name == 'apm':
            qs = q.mid().str(radius=False)
            rs = self.r.mid().str(radius=False)
            ps = self.p.mid().str(radius=False)
        else:
            qs = str(q)
            rs = str(self.r)
            ps = str(self.p)
        dist = qreal.dist_negbinomial(rs, ps)
        res = dist.isf(qs)
        return self.ctx.t(str(res))

    def mode(self):
        from xlcalcnet import qreal
        ctx = self.ctx
        if ctx.name == 'apm':
            rs = self.r.mid().str(radius=False)
            ps = self.p.mid().str(radius=False)
        else:
            rs = str(self.r)
            ps = str(self.p)
        dist = qreal.dist_negbinomial(rs, ps)
        res = dist.mode()
        return self.ctx.t(str(res))





    def c_x(self, t):
        ctx = self.ctx
        p = self.p
        r = self.r
        t = ctx.t(t)
        return ctx.pow( p / (1 - (1-p) * ctx.exp(t * ctx.j)), r)

    def m_x(self, t):   # for t < -log(1-p)
        ctx = self.ctx
        p = self.p
        r = self.r
        t = ctx.t(t)
        return ctx.pow( p / (1 - (1-p) * ctx.exp(t)), r)


    def mean(self):
        r = self.r
        p = self.p
        return r * (1-p) / p

    def moments(self, k):
        ctx = self.ctx
        mu = self.momentscentral(k)
        raw = ctx.rawmoments_from_centralmoments_list(mu, self.mean())
        return raw

    def momentscentral(self, k):
        ctx = self.ctx
        k = int(k)
        r = self.r
        p = self.p
        mu = [ctx.t(0)] * (k+1)
        mu[0] = ctx.t(1)
        mu[1] = ctx.t(0)
        if k==1: return mu
        mu[2] = r * (1-p) / (p*p)
        if k==2: return mu
        for j in range(3, k+1):
            sum1 = 0
            sum2 = 0
            for i in range(j-1):
                bk = ctx.binomial(j-1, i)
                sum1 += bk * mu[i]
                sum2 += bk * mu[i+1]
            mu[j] = mu[2] * sum1 + ((1-p)/p) * sum2
        return mu

    def cumulants(self, k):
        ctx = self.ctx
        mu = self.momentscentral(k)
        kappa = ctx.cumulants_from_centralmoments_list(mu, self.mean())
        return kappa




class ctx_hypergeometric(ctx_rv_discrete):

    def __init__(self, ctx, n, K, N):
        self.set_ctx(ctx)
        self.n = int(n)
        self.K = int(K)
        self.N = int(N)

        Lower = n+K-N
        if Lower < 0: Lower = 0
        if K < n: Upper = K
        else: Upper = n

        self.set_rangeleft(Lower)
        self.set_rangeright(Upper)

        self.set_supportleft(Lower)
        self.set_supportright(Upper)

    def pmf(self, k):
        ctx = self.ctx
        k = ctx.t(k)
        t1 = ctx.binomial(self.K, k)
        t2 = ctx.binomial(self.N-self.K, self.n-k)
        t3 = ctx.binomial(self.N, self.n)
        res = t1*t2/t3
        return res

    def pmf_vector(self, count):
        ctx = self.ctx
        start = self.n + self.K - self.N
        if start < 0:
            start = 0
        stop = self.K
        if self.n < self.K:
            stop = self.n
        print("stop:", stop)
        pmfvec = ctx.matrix(stop+1, 1)
        for k in range(start, stop+1):
            pmfvec[k] = self.pmf(k)
        return pmfvec


    def cdf(self, k):
        from xlcalcnet import mp, mpm
        ctx = self.ctx
        k = ctx.t(k)
        t1 = ctx.binomial(self.n, k+1)
        t2 = ctx.binomial(self.N-self.n, self.K-k-1)
        t3 = ctx.binomial(self.N, self.K)
        t4 = t1*t2/t3
        k = mpm.t(k)
        n = mpm.t(self.n)
        K = mpm.t(self.K)
        N = mpm.t(self.N)
        t5 = mp.hyp3f2(1, k+1-K, k+1-n, k+2, N+k+2-K-n, 1)
        res = 1-t4*t5
        return res


    def sf(self, k):
        from xlcalcnet import mp, mpm
        ctx = self.ctx
        k = ctx.t(k)
        t1 = ctx.binomial(self.n, k+1)
        t2 = ctx.binomial(self.N-self.n, self.K-k-1)
        t3 = ctx.binomial(self.N, self.K)
        t4 = t1*t2/t3
        k = mpm.t(k)
        n = mpm.t(self.n)
        K = mpm.t(self.K)
        N = mpm.t(self.N)
        t5 = mp.hyp3f2(1, k+1-K, k+1-n, k+2, N+k+2-K-n, 1)
        res = t4*t5
        return res


    def qtf(self, q):
        from xlcalcnet import qreal
        ctx = self.ctx
        q = ctx.t(q)
        if ctx.name == 'apm':
            qs = q.mid().str(radius=False)
        else:
            qs = str(q)
        dist = qreal.dist_hypergeometric(self.n, self.K, self.N)
        res = dist.qtf(qs)
        return self.ctx.t(str(res))

    def isf(self, q):
        from xlcalcnet import qreal
        ctx = self.ctx
        q = ctx.t(q)
        if ctx.name == 'apm':
            qs = q.mid().str(radius=False)
        else:
            qs = str(q)
        dist = qreal.dist_hypergeometric(self.n, self.K, self.N)
        res = dist.isf(qs)
        return self.ctx.t(str(res))

    def mode(self):
        from xlcalcnet import qreal
        ctx = self.ctx
        dist = qreal.dist_hypergeometric(self.n, self.K, self.N)
        res = dist.mode()
        return self.ctx.t(str(res))





    def c_x(self, t):
        ctx = self.ctx
        N = self.N
        K = self.K
        n = self.n
        t = ctx.t(t)
        t1 = ctx.binomial(N - K, n)
        t2 = ctx.binomial(N, n)
        t3 = ctx.hyperg_2f1(-n,-K, N-K-n, ctx.exp(t * ctx.j))
        res = (t1/t2) * t3
        return res

    def m_x(self, t):
        ctx = self.ctx
        N = self.N
        K = self.K
        n = self.n
        t = ctx.t(t)
        t1 = ctx.binomial(N - K, n)
        t2 = ctx.binomial(N, n)
        t3 = ctx.hyperg_2f1(-n,-K, N-K-n, ctx.exp(t))
        res = (t1/t2) * t3
        return res


    def moments(self, k):
        ctx = self.ctx
        k = int(k)
        rmax = k
        M = ctx.t(self.K)
        NN = ctx.t(self.N)
        n = ctx.t(self.n)
        T = [ctx.t(0)] * (rmax+2)
        S = [[ctx.t(0)] * (rmax+2) for _ in range(rmax+3)]
        mu = [ctx.t(0)] * (rmax+2)
        mu[0] = ctx.t(1)
        T[1] = n * M / NN
        for j in range(1, rmax+1):
            S[j][j] = ctx.t(1)
        jmax = rmax
        if jmax > n:
            jmax = n
        if jmax > M:
            jmax = M
        for j in range(1, jmax+1):
            T[j + 1] = T[j] * (n - j) * (M - j) / (NN - j)
        for i in range(1, rmax+1):
            for j in range(1, rmax+1):
                S[i + 1][j] = j * S[i][j] + S[i][j - 1]
        for i in range(1, rmax+1):
            for j in range(1, jmax+1):
                mu[i] = mu[i] + S[i][j] * T[j]
        return mu






