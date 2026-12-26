# -*- coding: utf-8 -*-
"""
Spyder Editor
"""


##from xlcalcnet.dist_elementary import \
##    ctx_arcsine, ctx_cauchy, ctx_dagum, ctx_exponential, ctx_fisk, \
##    ctx_frechet, ctx_gev, ctx_genpareto, ctx_gompertz, ctx_gumbel, \
##    ctx_hyperexponential, ctx_kumaraswamy, ctx_laplace, ctx_logistic,  \
##    ctx_lomax, ctx_pareto, ctx_rayleigh, ctx_shifted_gompertz,   \
##    ctx_singh_maddala, ctx_triangular, ctx_uniform, ctx_weibull

from xlcalcnet.dist_elementary import \
    ctx_arcsine, ctx_cauchy, ctx_exponential,  \
    ctx_gumbel, \
    ctx_hyperexponential, ctx_kumaraswamy, ctx_laplace, ctx_logistic,  \
    ctx_pareto, ctx_rayleigh,    \
    ctx_triangular, ctx_uniform, ctx_weibull


##from xlcalcnet.dist_errorfunction import \
##    ctx_birnb_saunders, ctx_emg, ctx_folded_normal, ctx_half_normal,  \
##    ctx_johnson_sb, ctx_johnson_su, ctx_levy, ctx_lognormal, ctx_moyal, \
##    ctx_normal, ctx_normal_max, ctx_normal_maxmod, ctx_sasnormal,  \
##    ctx_skewnormal, ctx_trunc_normal, ctx_wald

from xlcalcnet.dist_errorfunction import \
    ctx_levy, ctx_lognormal, ctx_moyal, \
    ctx_normal,  \
    ctx_skewnormal,  ctx_wald

##from xlcalcnet.dist_gammafunction import \
##    ctx_amoroso, ctx_chi, ctx_chi2, ctx_logrv_chi2, ctx_gamma, ctx_hypoexp, \
##    ctx_invchi2, ctx_invgamma, ctx_maxwell, ctx_lindley, ctx_nakagami, \
##    ctx_skew_exp_power, ctx_stacy

from xlcalcnet.dist_gammafunction import \
    ctx_chi, ctx_chi2, ctx_gamma,  \
    ctx_inverse_chi2, ctx_inverse_gamma, ctx_maxwell, ctx_nakagami

##from xlcalcnet.dist_betafunction import \
##    ctx_beta, ctx_logrv_beta, ctx_beta_prime, ctx_genbeta1, ctx_genbeta2, \
##    ctx_genlogistic, ctx_gen_beta_exp, ctx_feller_pareto, ctx_fisher_f, \
##    ctx_fisher_z, ctx_student_t, ctx_skew_t, ctx_pearson_rho \

from xlcalcnet.dist_betafunction import \
    ctx_beta,  \
    ctx_fisher_f, \
    ctx_student_t

from xlcalcnet.dist_noncentral import \
    ctx_chi2_nc, ctx_chi_nc, ctx_rice, ctx_student_t_nc, \
    ctx_pearson_rho_nc, ctx_fisher_f_nc, ctx_beta_nc_type_I, \
    ctx_logrv_beta_nc_type_II, ctx_fisher_r2, \
    ctx_logrv_fisher_1mr2, ctx_student_t_2nc, ctx_fisher_f_2nc

from xlcalcnet.dist_mcp_means import \
    ctx_nmax_corr, ctx_nmm_corr, ctx_normal_range, ctx_smax, ctx_smm, \
    ctx_dunnett1_t, ctx_dunnett2_t, ctx_nair_t, ctx_halperin_t,  \
    ctx_studentized_range

from xlcalcnet.dist_mvstats import \
    ctx_lrt_s0, ctx_lrt_x0_s0, ctx_betaproduct, ctx_logrv_betaproduct,  \
    ctx_bartlett, ctx_wilks_ip, ctx_mauchley, ctx_wilks_cs, ctx_wilks_iblocks,\
    ctx_box_nsame_cov, ctx_box_nsame_means_cov, ctx_box_cov, ctx_box_mvn, \
    ctx_roy, ctx_wilks_lambda, ctx_pillai_v, ctx_hotelling_t2, \
    ctx_wilks_lambda_glm,  ctx_wilks_lambda_corr

##from xlcalcnet.dist_misc_cont import \
##    ctx_levy_alpha_stable, ctx_landau, ctx_pearson_type_IV, ctx_meixner, \
##    ctx_voigt_profile, ctx_wrapped_cauchy, ctx_wrapped_normal, \
##    ctx_von_mises, ctx_gen_inv_gaussian, ctx_harmonic, ctx_halphen_a, \
##    ctx_halphen_b, ctx_halphen_ib,  ctx_gen_hyperbolic, ctx_hyperbolic, \
##    ctx_variance_gamma

from xlcalcnet.dist_misc_cont import \
    ctx_landau


##from xlcalcnet.dist_elementary_discrete import \
##    ctx_geometric, ctx_poisson, ctx_logseries, ctx_skellam, ctx_binomial, \
##    ctx_negative_binomial, ctx_delaporte, ctx_betapoisson, ctx_betabinomial, \
##    ctx_beta_negbinomial, ctx_hypergeometric, ctx_neghypergeo, ctx_polya, \
##    ctx_genhypergeo, ctx_hypergeo_nc_fisher, ctx_zeta

from xlcalcnet.dist_elementary_discrete import \
    ctx_bernoulli, ctx_geometric, ctx_poisson,  ctx_binomial, \
    ctx_negative_binomial, \
    ctx_hypergeometric

##from xlcalcnet.dist_lattice_ranktests import \
##    ctx_wilcoxon, ctx_bennett, ctx_mann_whitney_u, ctx_mann_whitney_u_lehmann,\
##    ctx_mann_whitney_u_milton, ctx_kendall_tau, ctx_jterpsta_s, ctx_page_l, \
##    ctx_page_l_nc_milton

from xlcalcnet.dist_lattice_ranktests import \
    ctx_wilcoxon, ctx_mann_whitney_u, ctx_mann_whitney_u_lehmann,\
    ctx_mann_whitney_u_milton, ctx_kendall_tau, ctx_jterpsta_s, ctx_page_l, \
    ctx_page_l_nc_milton

from xlcalcnet.dist_nonlattice_ranktests import \
    ctx_friedman, ctx_kruskal_wallis


from xlcalcnet import mathmp, mathstr
from xlcalcnet.mpmath import mp
from xlcalcnet import ctx_shared
from xlcalcnet import ctx07StatDataAnalysis
from xlcalcnet import ctx11PmfVector

ctxm = ctx_shared.ctxUtil()
stat = ctx07StatDataAnalysis.inferential_statistics()
#pmfvec = ctx11PmfVector


# class mpm():
class mpm():
    ''' a numerical class in arbitrary precision '''

    # %% General functions

    def pmfvec(self):
        return ctx11PmfVector

    def __init__(self):
        pass

    def prec_(self, n):
        mp.prec = n
        self._prec = mp.prec
        self._dps = mp.dps

    def dps_(self, n):
        mp.dps = n
        self._prec = mp.prec
        self._dps = mp.dps

    def getprec_(self):
        return self._prec

    def getdps_(self):
        return self._dps



# %% 02 Contexts and a minimal set of context functions


# %%%  2.4 Contexts in xlcalcnet: common interface


# 2.4.1 A minimal set of context functions


    @property
    def name(self):
        ''' returns the name of the class as string '''
        return "mpm"

    @property
    def fmtname(self):
        return "    mpm"

    @property
    def realctx(self):
        return self

    @property
    def cplxctx(self):
        return self

    def fmt(self, z):
        z = self.t(z)
        s1 = str(z.real)
        if self.ismpf(z):
            return ' ' + s1
        else:
            s2 = str(z.imag)
            return " " + "(" + s1 + ", " + s2 + ")"

    def VecParams(self, *args):
        plist = []
        for i in range(len(args)):
            plist.append(self.t(args[i]))
        return plist


    @property
    def realtype(self):
        return mp.mpf

    @property
    def complextype(self):
        return mp.mpc




# 2.3.2 Creating a real number

    def mpf(self, x):
        ''' returns a real number of type mpf '''
        x = self.t(x)
        return mp.mpf(x)

# 2.4.3 Creating a complex number

    def mpc(self, x, y=None):
        ''' returns a complex number of type mpc '''
        z = self.t(x, y)
        return mp.mpc(z)


# 2.1.4 Getting and setting the current precision (in bits)

    @property
    def prec(self):
        ''' gets or sets the current binary precision (in bits) as
        integer '''
        return mp.prec

    @prec.setter
    def prec(self, value):
        mp.prec = int(value)


# 2.1.5 Getting and setting the current decimal precision (in digits)

    @property
    def dps(self):
        ''' gets or sets the current decimal precision (in digits) as
        integer '''
        return mp.dps

    @dps.setter
    def dps(self, value):
        mp.dps = int(value)


# 2.1.6 Getting and setting the current decimal precision (in digits)

    @property
    def pretty(self):
        ''' gets or sets whether pretty formatting is active '''
        return mp.pretty

    @pretty.setter
    def pretty(self, value):
        mp.pretty = bool(value)


# %%%  2.2 Arithmetic operations

# This is implemented in mp, iv, dp


# 2.2.1 Addition using a custom precision and rounding mode


    def fma(self, x, y, z):
        return x * y + z

    def fmax(self, x, y):
        if (x >= y): return x
        else: return y

    def fmin(self, x, y):
        if (x <= y): return x
        else: return y



    def fadd(self, x, y, **kwargs):
        """ returns the sum of x and y """
        return mp.fadd(x, y, **kwargs)


# 2.2.2 Subtraction using a custom precision and rounding mode

    def fsub(self, x, y, **kwargs):
        ''' returns the difference of x and y '''
        return mp.fsub(x, y, **kwargs)


# 2.2.3 Negation of a number using a custom precision and rounding mode

    def fneg(self, x, **kwargs):
        ''' returns the negation of x '''
        return mp.fneg(x, **kwargs)


# 2.2.4 Multiplication using a custom precision and rounding mode

    def fmul(self, x, y, **kwargs):
        ''' returns the product of x and y '''
        return mp.fmul(x, y, **kwargs)


# 2.2.5 Division using a custom precision and rounding mode

    def fdiv(self, x, y, **kwargs):
        ''' returns the quotient of x and y '''
        return mp.fdiv(x, y, **kwargs)


# 2.2.6 Modular division (real numbers only)

    def fmod(self, x, y):
        ''' returns x mod y '''
        x = self.t(x)
        y = self.t(y)
        return mp.fmod(x, y)


# 2.2.7 Sum of a finite number of terms

    def fsum(self, terms, absolute=False, squared=False):
        ''' returns the sum of terms '''
        return mp.fsum(terms, absolute, squared)


# 2.2.8 Product of a finite number of factors

    def fprod(self, factors):
        ''' returns the product of factors '''
        return mp.fprod(factors)


# 2.2.9 Dot product

    def fdot(self, A, B=None, conjugate=False):
        ''' returns the dot product of A and B '''
        return mp.fdot(A, B, conjugate)


# %%%  2.3 Functions related to intervals and balls

# 2.3.1 Middle value of an interval or ball

    def mid(self, z):
        ''' returns the middle value of an interval or ball '''
        z = self.t(z)
        return z


# 2.3.2 Radius of an interval or ball

    def radius(self, z):
        ''' returns the Radius of an interval or ball '''
        return self.t(0)


# 2.3.3 Left border of an interval or ball

    def left(self, z):
        ''' returns the left border of an interval or ball '''
        z = self.t(z)
        return z


# 2.3.4 Right border of an interval or ball

    def right(self, z):
        ''' returns the right border of an interval or ball '''
        z = self.t(z)
        return z


# 2.3.5 Absolute value of the left end of an interval

    def absmin(self, z):   # infimum
        ''' returns the absolute value of the left end of an interval '''
        return mp.absmin(z)


# 2.3.6 Absolute value of the right end of an interval

    def absmax(self, z):   # supremum
        ''' returns the absolute value of the right end of an interval '''
        return mp.absmax(z)


# %%%  2.4 Complex components

# 2.4.1 Absolute value of a real or complex number

    def abs(self, z):
        ''' returns the absolute value of a real or complex number '''
        z = self.t(z)
        return mp.fabs(z)

    def fabs(self, z):
        ''' returns the absolute value of a real or complex number '''
        z = self.t(z)
        return mp.fabs(z)


# 2.4.2 Sign of a real or complex number

    def sign(self, z):
        ''' returns the sign of a real or complex number '''
        z = self.t(z)
        return mp.sign(z)


# 2.4.3 Real part of a real or complex number

    def re(self, z):
        ''' returns the real part of a real or complex number '''
        z = self.t(z)
        return mp.re(z)


# 2.4.3 Real part of a real or complex number

    def real(self, z):
        ''' returns the real part of a real or complex number '''
        z = self.t(z)
        return mp.re(z)


# 2.4.4 Imaginary part of a real or complex number

    def im(self, z):
        ''' returns the imaginary part of a real or complex number '''
        z = self.t(z)
        return mp.im(z)


# 2.4.4 Imaginary part of a real or complex number

    def imag(self, z):
        ''' returns the imaginary part of a real or complex number '''
        z = self.t(z)
        return mp.im(z)


# 2.4.5 Argument (or phase) of a real or complex number

    def arg(self, z):
        ''' returns the argument (or phase) of a real or complex number '''
        z = self.t(z)
        return mp.arg(z)


# 2.4.5 Argument (or phase) of a real or complex number

    def phase(self, z):
        ''' returns the argument (or phase) of a real or complex number '''
        z = self.t(z)
        return mp.arg(z)


# 2.4.6 Conjugate of a real or complex number

    def conj(self, z):
        ''' returns the conjugate of a real or complex number '''
        z = self.t(z)
        return mp.conj(z)


# 2.4.7 Polar representation of a real or complex number

    def polar(self, z):
        ''' returns the polar representation of a real or complex number '''
        z = self.t(z)
        return mp.polar(z)


# 2.4.8 Rectangular coordinates calculated from the polar representation of a
    # real or complex number

    def rect(self, r, phi):
        '''
        returns the rectangular coordinates calculated from the polar
        representation of a real or complex number
        '''
        r = self.t(r)
        phi = self.t(phi)
        return mp.rect(r, phi)


# %%%  2.5 Integer and fractional parts

# 2.5.1 Floor of a real or complex number

    def floor(self, z):
        ''' returns the floor of a real or complex number '''
        z = self.t(z)
        return mp.floor(z)


# 2.5.2 Ceiling of a real or complex number

    def ceil(self, z):
        ''' returns the ceiling of a real or complex number '''
        z = self.t(z)
        return mp.ceil(z)


    def round(self, z):
        z = self.t(z)
        return self.nint(z)




    def rint(self, z):
        return self.nint(z)

    def nearbyint(self, z):
        return self.nint(z)


    def trunc(self, x):
        x = self.t(x)
        return self.floor(x) if x >= 0 else self.ceil(x)


    def lrint(self, z):
        from xlcalcnet import ereal
        z = self.t(z)
        s = ereal.t(z)
        return ereal.lrint(s)

    def llrint(self, z):
        from xlcalcnet import ereal
        z = self.t(z)
        s = ereal.t(z)
        return ereal.llrint(s)


    def lround(self, z):
        from xlcalcnet import ereal
        z = self.t(z)
        s = ereal.t(z)
        return ereal.lround(s)

    def llround(self, z):
        from xlcalcnet import ereal
        z = self.t(z)
        s = ereal.t(z)
        return ereal.llround(s)



# 2.5.3 Nearest integer(s) of a real or complex number

    def nint(self, z):
        ''' returns the nearest integer(s) of a real or complex number '''
        z = self.t(z)
        return mp.nint(z)


# 2.5.4 Fractional part of a real or complex number

    def frac(self, z):
        ''' returns the fractional part of a real or complex number '''
        z = self.t(z)
        return mp.frac(z)


# %%%  2.6 Tolerances and approximate comparisons

# 2.6.1 Chopping off small real or imaginary parts

    def chop(self, x, tol=None):
        ''' Chopping off small real or imaginary parts '''
        return mp.chop(x, tol)


# 2.6.2 Testing if 2 numbers are almost equal

    def almosteq(self, s, t, rel_eps=None, abs_eps=None):
        ''' Testing if 2 numbers are almost equal '''
        return mp.almosteq(s, t, rel_eps, abs_eps)


# %%%  2.7 Properties of numbers


# 2.7.1 Testing for a real number in a given context

    def signbit(self, z):
        if (z < 0): return 1
        else: return 0



    def ismpf(self, z):
        ''' Testing for a real number in a given context '''
        return isinstance(z, mp.mpf)


# 2.7.2 Testing for a complex number in a given context

    def ismpc(self, z):
        ''' Testing for a complex number in a given context '''
        return isinstance(z, mp.mpc)


# 2.7.3 Testing if a real or complex number is infinite

    def isinf(self, z):
        ''' Testing if a real or complex number is infinite '''
        return mp.isinf(z)




    def isposinf(self, z):
        z = self.t(z)
        return mp.isinf(z) and z>0

    def isneginf(self, z):
        z = self.t(z)
        return mp.isinf(z) and z<0

    def iszero(self, z):
        z = self.t(z)
        return z==0

    def isone(self, z):
        z = self.t(z)
        return z==1

    def isinteger(self, z):
        z = self.t(z)
        return mp.isint(z)






# 2.7.4 Testing if a real or complex number is NaN

    def isnan(self, z):
        ''' Testing if a real or complex number is NaN '''
        return mp.isnan(z)


# 2.7.5 Testing if a real or complex number is "normal"



    def isnormal(self, z):
        ''' Testing if a real or complex number is "normal" '''
        return mp.isnormal(z)





    def isnumber(self, z):
        z = self.t(z)
        return not(self.isinf(z) or self.isnan(z))

    def isregular(self, z):
        z = self.t(z)
        return self.isnumber(z) and (z != self.t(0))

    def isunordered(self, x, y):
        x = self.t(x)
        y = self.t(y)
        return self.isnan(x) or self.isnan(y)

    def fitsint32(self, z):
        z = self.t(z)
        if not(self.isnumber(z)): return False
        return (z >= self.t('-2147483648')) and (z <= self.t('2147483647'))

    def fitsint64(self, z):
        z = self.t(z)
        if not(self.isnumber(z)): return False
        return (z >= self.t('-9223372036854775808')) and (z <= self.t('9223372036854775807'))







# 2.7.6 Testing if a real or complex number is finite

    def isfinite(self, z):
        ''' Testing if a real or complex number is finite '''
        return mp.isfinite(z)


# 2.7.7 Testing if a real or complex number is integer-valued

    def isint(self, z):
        ''' Testing if a real or complex number is integer-valued '''
        return mp.isint(z)


# 2.7.8 Calculating x * 2^n efficiently for a real number



    def copysign(self, x, y):
        x = self.t(x)
        y = self.t(y)
        return self.abs(x) * self.sign(y)


    def fdim(self, x, y):
        x = self.t(x)
        y = self.t(y)
        if (x > y): return x - y
        else: return self.zero


    def ldexp(self, x, n):
        ''' Calculating x * 2^n efficiently for a real number '''
        x = self.t(x)
        n = int(n)
        return mp.ldexp(x, n)

    def scalbn(self, x, n):
        return self.ldexp(x, n)

    def scalbln(self, x, n):
        return self.ldexp(x, n)


# 2.7.9 Calculating (y,n) such that  x = y * 2^n (real numbers only)

    def frexp(self, x):
        ''' Calculating (y,n) such that  x = y * 2^n (real numbers only) '''
        x = self.t(x)
        return mp.frexp(x)


    def logb(self, z):
        z = self.t(z)
        res = self.frexp(z)
        return self.t(res[1] - 1)


    def ilogb(self, z):
        z = self.t(z)
        res = self.frexp(z)
        return int(res[1] - 1)


# 2.7.10 Quick logarithmic magnitude estimate

    def mag(self, x):
        ''' Quick logarithmic magnitude estimate '''
        return mp.mag(x)


# 2.7.11 Nearest integer and distance estimate

    def nint_distance(self, x):
        ''' Nearest integer and distance estimate '''
        return mp.nint_distance(x)


    def modf(self, x):
        x = self.t(x)
        return (self.trunc(x), self.fractionalpart(x))

    def frac(self, x):
        x = self.t(x)
        return x - self.floor(x)

    def fractionalpart(self, x):
        x = self.t(x)
        s = self.sign(x)
        x = abs(x)
        res = x - self.floor(x)
        return s * res

    def remainder(self, x, y):
        x = self.t(x)
        y = self.t(y)
        n = self.nint(x/y)
        res = x - n * y
        return res

    def remquo(self, x, y):
        from xlcalcnet import ereal
        res1 = ereal.remquo(x, y)
        i1 = int(res1.Item2)
        res0 = self.remainder(x,y)
        return (res0, i1)

    def ulp(self, x):
        # Note: eps = ulp(0)
        x = self.t(x)
        if x < 0: x = -x
        # See https://github.com/mpmath/mpmath/issues/1020
        # See https://docs.python.org/3/library/math.html#math.ulp
        _, _, e, bc = x._mpf_
        return mp.mpf((0, 1, e + (bc - mp.prec), 1))

    def epsilon(self):
        return self.eps

    def maxvalue(self):
        return self.t('2.09857871646738769240435811688383907063809796547335262778664622571024044777576820818355304E+323228496')

    def lowestvalue(self):
        return self.t('-2.09857871646738769240435811688383907063809796547335262778664622571024044777576820818355304E+323228496')

    def minposvalue(self):
        return self.t('2.38256490488795107321616978173267452041519612555923978795502375260094538610432437489305775E-323228497')


    def nextafter(self, x, y):
        # See https://docs.python.org/3/library/math.html#math.nextafter
        x = self.t(x)
        y = self.t(y)
        if x == y: return y
        if x < y: return x + self.ulp(x)
        if x > y: return x - self.ulp(x)


# %%%  2.8 Number generation

# 2.8.1 "Lazy" representation of a fraction

    def fraction(self, p, q):
        ''' "Lazy" representation of a fraction '''
        return mp.fraction(p, q)


# 2.8.2 Generation of random numbers

    def rand(self):
        ''' Generation of random numbers '''
        return mp.rand()


# 2.8.3 Generation of a list of real numbers

    def arange(self, *args):
        ''' Generation of a list of real numbers '''
        return mp.arange(*args)


# 2.8.4 Generation of a list of evenly spaced real numbers

    def linspace(self, *args, **kwargs):
        ''' Generation of a list of evenly spaced real numbers '''
        return mp.arange(*args, **kwargs)


# %%%  2.9 Exact mathematical constants

    @property
    def zero(self):
        ''' returns zero '''
        return +mp.zero

    @property
    def negzero(self):
        ''' returns -zero '''
        return -mp.zero

    @property
    def one(self):
        ''' returns one '''
        return +mp.one

    @property
    def j(self):
        ''' returns the imaginary unit '''
        return +mp.j

    @property
    def onej(self):
        ''' returns the imaginary unit '''
        return +mp.j

    @property
    def inf(self):
        ''' returns positive infinity '''
        return +mp.inf

    @property
    def ninf(self):
        ''' returns negative infinity '''
        return +mp.ninf

    @property
    def neginf(self):
        ''' returns negative infinity '''
        return +mp.ninf

    @property
    def nan(self):
        ''' returns Not-a-Number: NaN '''
        return +mp.nan



# %%%  2.10 Approximate mathematical constants

# 2.10.1 Machine Epsilon

    @property
    def eps(self):
        ''' returns the machine epsilon '''
        return +mp.eps()


# 2.10.2 Log2 (ln(2))

    @property
    def ln2(self):
        ''' returns the natural logarithm of 2 '''
        return +mp.ln2


# 2.10.3 Log10 (ln(10))

    @property
    def ln10(self):
        ''' returns the natural logarithm of 10 '''
        return +mp.ln10


# 2.10.4 Pi (pi)

    @property
    def pi(self):
        ''' returns pi '''
        return +mp.pi


# 2.10.5 Euler e (exp(1)

    @property
    def e(self):
        ''' returns Euler's e (exp(1) '''
        return +mp.e


# 2.10.6 Euler-Mascheroni constant gamma

    @property
    def euler(self):
        ''' returns the Euler-Mascheroni constant gamma '''
        return +mp.euler

    @property
    def egamma(self):
        ''' returns the Euler-Mascheroni constant gamma '''
        return +mp.euler


# 2.10.7 Golden ratio phi

    @property
    def phi(self):
        ''' returns the Golden ratio phi '''
        return +mp.phi


# 2.10.8 Catalan's constant

    @property
    def catalan(self):
        ''' returns Catalan's constant '''
        return +mp.catalan


# 2.10.9 Khinchin's constant

    @property
    def khinchin(self):
        ''' returns Khinchin's constant '''
        return +mp.khinchin


# 2.10.10 Glaisher's constant

    @property
    def glaisher(self):
        ''' returns Glaisher's constant '''
        return +mp.glaisher


# 2.10.11 Apéry's constant

    @property
    def apery(self):
        ''' returns Apéry's constant '''
        return +mp.apery


# 2.10.12 Degree

    @property
    def degree(self):
        ''' returns degree = pi/180 '''
        return +mp.degree


# %%%  2.11 Utility functions


# 2.11.1 Convertion of scalars

    def t(self, x, y=None):
        ''' Convertion of scalars '''
        #return mathmp.convert(x, y)
        return mathstr.t_mpm(x, y)

    def matrix(self, n, m):
        return mp.matrix(n,m)


# 2.11.1 Convertion of scalars

    def convert(self, x, y=None):
        ''' Convertion of scalars '''
        return mathmp.convert(x, y)


# 2.11.1 Convertion of scalars

    def mpmathify(self, x, y=None):
        ''' Convertion of scalars '''
        return mathmp.convert(x, y)

# 2.11.1 Union of 2 scalars
    # this is missing for this data type


# 2.11.3 Decimal string literals with n significant digits (scalars, lists,
    # tuples, matrices)

    def nstr(self, x, n=6, **kwargs):
        '''
        Decimal string literals with n significant digits
        (scalars, lists, tuples, matrices)
        '''
        return mp.nstr(x, n, **kwargs)


# 2.11.4 Printing with nsignificant digits (scalars, lists, tuples, matrices)

    def nprint(self, x, n=6, **kwargs):
        '''
        Printing with nsignificant digits
        (scalars, lists, tuples, matrices)
        '''
        mp.nprint(x, n, **kwargs)


# 2.11.5 Tabular show
# !!! missing in documentation !!!

    def show(self, items, aligned=True):
        ''' Tabular show '''
        mathmp.show(items, aligned)


# dispose later


    def to_float(self, z):
        return float(z)

    def to_mpf(self, z):
        return mp.mpf(z)

    def from_mpf(self, z):
        return mp.mpf(z)


# %%%  2.12 Precision management

# 2.12.1 Automatic precision management

    def autoprec(self, f, maxprec=None, catch=(), verbose=False):
        ''' Automatic precision management '''
        return mp.autoprec(f, maxprec, catch, verbose)


# 2.12.2 Temporarily setting the working precision (prec)

    def workprec(self, n, normalize_output=False):
        ''' Temporarily setting the working precision (prec) '''
        return mp.workprec(n, normalize_output)


# 2.12.3 Temporarily setting the decimal precision (dps)

    def workdps(self, n, normalize_output=False):
        ''' Temporarily setting the decimal precision (dps) '''
        return mp.workdps(n, normalize_output)


# 2.12.4 Temporarily adding working precision (prec)

    def extraprec(self, n, normalize_output=False):
        ''' Temporarily adding working precision (prec) '''
        return mp.extraprec(n, normalize_output)


# 2.12.5 Temporarily adding decimal precision (dps)

    def extradps(self, n, normalize_output=False):
        ''' Temporarily adding decimal precision (dps) '''
        return mp.extradps(n, normalize_output)


# %%%  2.13 Performance and debugging

# 2.13.1 Reusing computed values, given a minimal precision

    def memoize(self, f):
        ''' Reusing computed values, given a minimal precision '''
        return mp.memoize(f)


# 2.13.2 Setting the maximal number of function calls

    def maxcalls(self, f, N):
        ''' Setting the maximal number of function calls '''
        return mp.maxcalls(f, N)

# monitor and timing are not ctx functions


# %%%  2.14 Additonal functionality

# 2.14.1 plotting of 2D functions
# !!! missing in documentation !!!

    def plot(self, f, xlim=[- 5, 5], ylim=None, points=200, file=None,
             dpi=None, singularities=[], axes=None):
        ''' plotting of 2D functions '''
        res = mp.plot(f, xlim, ylim, points, file, dpi, singularities, axes)
        return res


# %% 03 Scalar elementary functions


# %%%  3.1 Exponential and related functions

# 3.1.1 Exponential function exp(x)

    def exp(self, z):
        '''Returns exp(z), the exponential function of z.'''
        z = self.t(z)
        return mp.exp(z)


# 3.1.2 Exponential function expj

    def expj(self, z):
        '''Returns expj(z) = cos(z) + i * sin(z).'''
        z = self.t(z)
        return mp.expj(z)


# 3.1.3 Exponential function expjpi

    def expjpi(self, z):
        '''Returns expjpi(z) = cos(pi*z) + i * sin(pi*z).'''
        z = self.t(z)
        return mp.expjpi(z)


# 3.1.4 Exponential function with base 10,

    def exp10(self, z):
        '''Returns exp10(z) = exp(z*ln(10)).'''
        z = self.t(z)
        return mp.exp(z * mp.log(10))


# 3.1.5 Exponential function with base 2,

    def exp2(self, z):
        '''Returns exp2(z) = exp(z*ln(2)).'''
        z = self.t(z)
        return mp.exp(z * mp.log(2))


# 3.1.6 Auxiliary function exp(z) - 1

    def expm1(self, z):
        '''Returns expm1(z) = exp(z)-1, computed accurately also for small z.'''
        z = self.t(z)
        return mp.expm1(z)


# 3.1.7 Auxiliary function 10^z - 1

    def exp10m1(self, z):
        '''Returns exp10m1(z) = exp10(z)-1,
        computed accurately also for small z.'''
        z = self.t(z)
        return mp.expm1(z * mp.log(10))


# 3.1.8 Auxiliary function 2^z - 1

    def exp2m1(self, z):
        '''Returns exp2m1(z) = exp2(z)-1,
        computed accurately also for small z.'''
        z = self.t(z)
        return mp.expm1(z * mp.log(2))


# 3.1.9 Relative error exponential (exp(z) - 1)/z

    def exprel(self, z):
        '''Returns exprel(z) = (exp(z) - 1)/z, 1 for z == 0.'''
        z = self.t(z)
        if (z == 0):
            return 1
        else:
            return mp.expm1(z)/z


# 3.1.10 Auxiliary function logistic(z) = 1/(1+exp(-z))

    def logistic(self, z):
        '''Returns logistic(z) = 1/(1+exp(-z)).'''
        z = self.t(z)
        return 1 / (1 + mp.exp(-z))


# %%%  3.2 Logarithms and related functions

# 3.2.1 Logarithm with base b, log_b(x)

##    def logb(self, z, b):
##        '''Returns the base b logarithm of z, logb(z,b) = ln(z)/ln(b).'''
##        z = self.t(z)
##        b = self.t(b)
##        return mp.log(z, b)


# 3.2.2 Natural logarithm ln(z)

    def ln(self, z):
        '''Returns the natural logarithm of z, ln(z) = log(z).'''
        z = self.t(z)
        return mp.ln(z)



    def log(self, z, b=None):
        '''Returns the natural logarithm of z, log(z) = ln(z).'''
        z = self.t(z)

        return mp.ln(z)


# 3.2.3 Auxiliary function log(z+1)

    def log1p(self, z):
        '''Returns log1p(z) = log(1+z) = ln(1+z), accurate also for small z.'''
        z = self.t(z)
        return mp.log1p(z)


# 3.2.4 Logarithm with base 10, log_10(z)

    def log10(self, z):
        '''Returns the base 10 logarithm of z, log10(z) = ln(z)/ln(10).'''
        z = self.t(z)
        return mp.log10(z)


# 3.2.5 Logarithm with base 2, log_2(z)

    def log2(self, z):
        '''Returns the base 2 logarithm of z, log2(z) = ln(z)/ln(2).'''
        z = self.t(z)
        return mp.log(z, 2)


# 3.2.6 Auxiliary function log(1 - exp(−|z|))

    def log1mexp(self, z):
        '''
        Returns log1mexp(z) = log(1 - exp(−|z|)),
        calculated in an accurate and efficient way.
        '''
        z = self.t(z)
        x = mp.fabs(z)
        if (mp.fabs(x) < 0.693):
            return mp.ln(-mp.expm1(-x))
        else:
            return mp.log1p(-mp.exp(-x))

        if (mp.fabs(z) > 0):
            return mp.ln(-mp.expm1(-z))
        else:
            return mp.log1p(-mp.exp(-z))


# 3.2.7 Auxiliary function log_2(1 + x)

    def log2p1(self, z):
        '''Returns log2p1(z) = mp.log1p(z) / mp.ln(2),
        accurate also for small z.'''
        z = self.t(z)
        return mp.log1p(z) / mp.ln(2)


# 3.2.8 Auxiliary function log10(1 + x)

    def log10p1(self, z):
        '''Returns log10p1(z) = mp.log1p(z) / mp.ln(10),
        accurate also for small z.'''
        z = self.t(z)
        return mp.log1p(z) / mp.ln(10)


# 3.2.9 Auxiliary function ln(1 − exp(x))

    def ln1mexp(self, z):
        '''
        Returns ln1mexp(z) = ln(-expm1(z)).
        For real input, the result is real-valued only for z < 0.
        '''
        z = self.t(z)
        return mp.ln(-mp.expm1(z))


# 3.2.10 Auxiliary function ln(1 + exp(x))

    def ln1pexp(self, z):
        '''Returns ln1pexp(z) = log1p(exp(z)).'''
        z = self.t(z)
        return mp.log1p(mp.exp(z))


# 3.2.11 Auxiliary function ln(1 + x) − x

    def ln1pmx(self, z):
        '''
        Returns ln1pmx(z) = log1p(z) - z, accurate also for -0.5 <= z <= 0.5.
        '''
        z = self.t(z)
        return mp.log1p(z) - z


# 3.2.12 Auxiliary function logit(x) = ln(x/(1-x))

    def logit(self, z):
        '''Returns logit(z) = ln(z/(1-z)), accurate also near x = 0.5.'''
        z = self.t(z)
        return mp.ln(z/(1-z))


# 3.2.13 Lambert W

    def lambertw(self, z, k=0):
        '''Returns lambertw(z), the Lambert W function z.'''
        z = self.t(z)
        k = int(k)
        return mp.lambertw(z, k)

    def lambert_wk(self, z, k=0):
        '''Returns lambertw(z), the Lambert W function z.'''
        z = self.t(z)
        k = int(k)
        return mp.lambertw(z, k)

    def lambert_w0(self, z, k=0):
        '''Returns lambertw(z), the Lambert W function z.'''
        z = self.t(z)
        return self.lambertw(z, 0)

    def lambert_wm1(self, z, k=0):
        '''Returns lambertw(z), the Lambert W function z.'''
        z = self.t(z)
        return self.lambertw(z, -1)


# 3.2.14 Arithmetic-geometric mean (AGM)

    def agm(self, a, b=1):
        '''Returns agm(a, b), the Arithmetic-geometric mean of a and b.'''
        a = self.t(a)
        b = self.t(b)
        return mp.agm(a, b)


# %%%  3.3 Square, roots and power functions

# 3.3.1 Square, x^2

    def square(self, z):
        '''Returns square(z) = z * z.'''
        z = self.t(z)
        return z * z


# 3.3.2 Square root

    def sqrt(self, z):
        '''Returns sqrt(z), the square root of z.'''
        z = self.t(z)
        return mp.sqrt(z)

    def sqr(self, z):
        '''Returns sqr(z) = z * z.'''
        z = self.t(z)
        return z * z

    def cube(self, z):
        '''Returns sqr(z) = z * z.'''
        z = self.t(z)
        return z * z * z


# 3.3.3 Reciprocal of the square root

    def rsqrt(self, z):
        '''Returns rsqrt(z),the reciprocal of the principal square root of z.'''
        z = self.t(z)
        return 1/mp.sqrt(z)


# 3.3.4 Auxiliary function sqtz(1+z) - 1

    def sqrt1pm1(self, z):
        '''Returns sqrt1pm1(z) = expm1(log1p(z)/2),
        accurate also for z near 0.'''
        z = self.t(z)
        return mp.expm1(mp.log1p(z)/2)


# 3.3.5 Cube root

    def cbrt(self, z):
        '''Returns cbrt(z), the cube root of z.'''
        z = self.t(z)
        return mp.cbrt(z)


# 3.3.6 Returns the cube root in a way which gives a negative real number
# for negative input (like surd)

    def cuberoot(self, z):
        '''
        Returns cuberoot(z), the cube root of z,  in a way which gives a
        negative real number for negative input (like surd).
        '''
        z = self.t(z)
        return mp.cbrt(z)


# 3.3.7 Nth root,

    def nthroot(self, z, n):
        '''Returns nthroot(z, n), the nth root of z.'''
        z = self.t(z)
        n = int(n)
        return mp.nthroot(z, n)

    def root_si(self, z, n):
        return self.nthroot(z, n)



# 3.3.8 Unit roots

    def unitroot(self, k, n):
        '''Returns unitroot(z, n), the n unit roots of z.'''
        n = int(n)
        return mp.unitroots(n)


# 3.3.9 Hypotenuse

    def hypot(self, a, b):
        '''Returns hypot(a, b) = sqrt(a^2 + b^2).'''
        a = self.t(a)
        b = self.t(b)
        return mp.sqrt(a*a + b*b)


# 3.3.10 Power function

    def power(self, a, b):
        '''Returns power(a, b) = exp(b*log(a)).'''
        a = self.t(a)
        b = self.t(b)
        return mp.power(a, b)

    def pow(self, a, b):
        '''Returns pow(a, b) = exp(b*log(a)).'''
        a = self.t(a)
        b = self.t(b)
        return mp.power(a, b)

    def pow_si(self, x, n):
        '''Returns pow(a, b) = exp(b*log(a)).'''
        return pow(x, n)


# 3.3.11 Auxiliary function a^b - 1

    def powm1(self, a, b):
        '''
        Returns powm1(a, b) = a^b - 1 = exp(b*log(a)) - 1 = expm1(b*log(a)).,
        computed accurately also when a^b is very close to 1.
        '''
        a = self.t(a)
        b = self.t(b)
        return mp.powm1(a, b)


# 3.3.12 Auxiliary function (1+a)^b

    def pow1p(self, a, b):
        '''
        Returns pow1p(a, b) = (1+a)^b = exp(b*log(1+a)) = exp(b*logp1(a)).,
        computed accurately also when a is very close to 0.
        '''
        a = self.t(a)
        b = self.t(b)
        return mp.exp(b * mp.log1p(a))


# 3.3.13 Auxiliary function (1+a)^b - 1

    def pow1pm1(self, a, b):
        '''
        Returns pow1pm1(a, b) = (1+a)^b - 1 = expm1(b*logp1(a)).,
        computed accurately also when a is very close to 0
        or (1+a)^b is very close to 1.
        '''
        a = self.t(a)
        b = self.t(b)
        return mp.expm1(b * mp.log1p(a))


# 3.3.14 Fibonacci numbers

    def fibonacci(self, z):
        '''Returns fibonacci(z), the zth Fibonacci number, F(z).'''
        z = self.t(z)
        return mp.fibonacci(z)


# 3.3.15 Fibonacci polynomials

    def fibpoly(self, n, z):
        '''Returns fibpoly(n, z), the nth Fibonacci polynomial, F(n,z).'''
        n = self.t(n)
        z = self.t(z)
        w = self.sqrt(z*z+4)
        return (1/w) * (((z+w)/2)**n - ((z-w)/2)**n)


# 3.3.16 Lucas numbers

    def lucas(self, n):
        '''Returns lucas(z), the zth Lucas number, L(z).'''
        n = self.t(n)
        phi = self.phi
        return phi**n + (-phi)**(-n)


# 3.3.17 Lucas polynomials

    def lucaspoly(self, n, z):
        '''Returns lucaspoly(n, z), the nth Lucas polynomial, F(n,z).'''
        n = self.t(n)
        z = self.t(z)
        w = self.sqrt(z*z+4)
        return (((z+w)/2)**n + ((z-w)/2)**n)


# %%%  3.4 Trigonometric functions

# 3.4.1 Radians

    def radians(self, x):
        '''Converts the degree angle x to radians.'''
        return mp.radians(x)


# 3.4.2 Degrees

    def degrees(self, x):
        '''Converts the radian angle x to a degree angle.'''
        return mp.degrees(x)


# 3.4.3 Sine

    def sin(self, z):
        '''Returns the (circular) sine of z.'''
        z = self.t(z)
        return mp.sin(z)


# 3.4.4 Cosine

    def cos(self, z):
        '''Returns the (circular) cosine of z.'''
        z = self.t(z)
        return mp.cos(z)


# 3.4.5 Sine and cosine

    def sin_cos(self, z):
        '''Returns simultaneously the (circular) sine and cosine of z.'''
        z = self.t(z)
        return mp.sin(z), mp.cos(z)


# 3.4.6 Tangent

    def tan(self, z):
        '''Returns the (circular) tangent of z.'''
        z = self.t(z)
        return mp.tan(z)


# 3.4.7 Secant

    def sec(self, z):
        '''Returns the (circular) secant of z.'''
        z = self.t(z)
        return mp.sec(z)


# 3.4.8 Cosecant

    def csc(self, z):
        '''Returns the (circular) cosecant of z.'''
        z = self.t(z)
        return mp.csc(z)


# 3.4.9 Cotangent

    def cot(self, z):
        '''Returns the (circular) cotangent of z.'''
        z = self.t(z)
        return mp.cot(z)


# 3.4.10 Haversine function hav(z) = (1-cos(z))/2

    def hav(self, z):
        '''Returns the haversine function hav(z) = (1-cos(z))/2.'''
        z = self.t(z)
        t = mp.sin(0.5 * z)
        return t*t


# 3.4.11 Auxiliary function sinpi, sin(pi*x)

    def sinpi(self, z):
        '''Returns sinpi(z) = sin(pi*z).'''
        z = self.t(z)
        return mp.sinpi(z)


# 3.4.14 Auxiliary function cospi = cos(pi*z)

    def cospi(self, z):
        '''Returns cospi(z) = cos(pi*z).'''
        z = self.t(z)
        return mp.cospi(z)

    def tanpi(self, z):
        '''Returns cospi(z) = cos(pi*z).'''
        z = self.t(z)
        return mp.sinpi(z) / mp.cospi(z)

    def cotpi(self, z):
        '''Returns cospi(z) = cos(pi*z).'''
        z = self.t(z)
        return mp.cospi(z) / mp.sinpi(z)

    def cscpi(self, z):
        '''Returns cospi(z) = cos(pi*z).'''
        z = self.t(z)
        return 1.0 / mp.sinpi(z)

    def secpi(self, z):
        '''Returns cospi(z) = cos(pi*z).'''
        z = self.t(z)
        return 1.0 / mp.cospi(z)



# 3.4.12 Cardinal sine, sinc(z) = sin(z)/z for z!=0; 1 for z==0

    def sinc(self, z):
        '''Returns the cardinal sine,
        sinc(z) = sin(z)/z for z!=0; 1 for z==0.'''
        z = self.t(z)
        return mp.sinc(z)


# 3.4.13 Auxiliary function sincpi(x) = sin(pi*z)/z for z!=0; 1 for z==0

    def sincpi(self, z):
        '''Returns sincpi(z) = sin(pi*z)/z for z!=0; 1 for z==0.'''
        z = self.t(z)
        return mp.sincpi(z)


# 3.4.14 Auxiliary function cospi = cos(pi*z)

    def cospi(self, z):
        '''Returns cospi(z) = cos(pi*z).'''
        z = self.t(z)
        return mp.cospi(z)


# %%%  3.5 Hyperbolic functions

# 3.5.1 Hyperbolic Sine

    def sinh(self, z):
        '''Returns the hyperbolic sine of z, sinh(z).'''
        z = self.t(z)
        return mp.sinh(z)


# 3.5.2 Hyperbolic Cosine

    def cosh(self, z):
        '''Returns the hyperbolic cosine of z, cosh(z).'''
        z = self.t(z)
        return mp.cosh(z)


# 3.5.3 Hyperbolic Tangent

    def tanh(self, z):
        '''Returns the hyperbolic tangent of z, tanh(z).'''
        z = self.t(z)
        return mp.tanh(z)


# 3.5.4 Hyperbolic Secant

    def sech(self, z):
        '''Returns the hyperbolic secant of z, sech(z).'''
        z = self.t(z)
        return mp.sech(z)


# 3.5.5 Hyperbolic Cosecant

    def csch(self, z):
        '''Returns the hyperbolic cosecant of z, csch(z).'''
        z = self.t(z)
        return mp.csch(z)


# 3.5.6 Hyperbolic Cotangent

    def coth(self, z):
        '''Returns the hyperbolic cotangent of z, coth(z).'''
        z = self.t(z)
        return mp.coth(z)


# %%%  3.6 Inverse trigonometric functions

# 3.6.1 Inverse Sine

    def asin(self, z):
        '''Returns the inverse (circular) sine of z, asin(z).'''
        z = self.t(z)
        return mp.asin(z)


# 3.6.2 Inverse Cosine

    def acos(self, z):
        '''Returns the inverse (circular) cosine of z, acos(z).'''
        z = self.t(z)
        return mp.acos(z)


# 3.6.3 Inverse Tangent

    def atan(self, z):
        '''Returns the inverse (circular) tangent of z, atan(z).'''
        z = self.t(z)
        return mp.atan(z)


# 3.6.4 Inverse Tangent, 2 real arguments

    def atan2(self, x, y):
        '''
        Returns the inverse (circular) tangent of z, atan2(x,y),
        using to real arguments, x, and y.
        '''
        return mp.atan2(x, y)


# 3.6.5 Inverse Secant

    def asec(self, z):
        '''Returns the inverse (circular) secant of z, asec(z).'''
        z = self.t(z)
        return mp.asec(z)


# 3.6.6 Inverse Cosecant

    def acsc(self, z):
        '''Returns the inverse (circular) cosecant of z, acsc(z).'''
        z = self.t(z)
        return mp.acsc(z)


# 3.6.7 Inverse Cotangent

    def acot(self, z):
        '''Returns the inverse (circular) cosecant of z, acot(z).'''
        z = self.t(z)
        return mp.acot(z)


# 3.6.8 Gudermannian function gd(x) = asin(tanh(x))

    def gd(self, z):
        '''Returns the Gudermannian function gd(x) = asin(tanh(x)).'''
        z = self.t(z)
        return mp.asin(mp.tanh(z))


# 3.6.9 Inverse haversine function archav(z) = acos(1-2z) = 2*asin(sqrt(z))

    def archav(self, z):
        '''
        Returns the inverse haversine function
        archav(z) = acos(1-2z) = 2*asin(sqrt(z)).
        '''
        z = self.t(z)
        return 2*mp.asin(mp.sqrt(z))


# %%%  3.7 Inverse hyperbolic functions

# 3.7.1 Inverse Hyperbolic Sine

    def asinh(self, z):
        '''Returns the inverse hyperbolic sine of z, asinh(z).'''
        z = self.t(z)
        return mp.asinh(z)


# 3.7.2 Inverse Hyperbolic Cosine

    def acosh(self, z):
        '''Returns the inverse hyperbolic cosine of z, acosh(z).'''
        z = self.t(z)
        return mp.acosh(z)


# 3.7.3 Inverse Hyperbolic Tangent

    def atanh(self, z):
        '''Returns the inverse hyperbolic tangent of z, atanh(z).'''
        z = self.t(z)
        return mp.atanh(z)


# 3.7.4 Inverse Hyperbolic Secant

    def asech(self, z):
        '''Returns the inverse hyperbolic secant of z, asech(z).'''
        z = self.t(z)
        return mp.asech(z)


# 3.7.5 Inverse Hyperbolic Cosecant

    def acsch(self, z):
        '''Returns the inverse hyperbolic cosecant of z, acsch(z).'''
        z = self.t(z)
        return mp.acsch(z)


# 3.7.6 Inverse Hyperbolic Cotangent

    def acoth(self, z):
        '''Returns the inverse hyperbolic cotangent of z, acoth(z).'''
        z = self.t(z)
        return mp.acoth(z)


# 3.7.7 Inverse Gudermannian function arcgd(x) = atanh(sin(x))

    def arcgd(self, z):
        '''Returns the inverse Gudermannian function,
        arcgd(x) = atanh(sin(x)).'''
        z = self.t(z)
        return mp.atanh(mp.sin(z))


# %%%  3.8 Factorials and related functions

# 3.8.1 Factorial

    def factorial(self, z):
        '''Returns the factorial of z, z! = Gamma(z+1).'''
        z = self.t(z)
        return mp.factorial(z)


# 3.8.2 Binomial coefficient

    def binomial(self, n, k):
        '''Returns binomial(n, k), the binomial coefficient n!/(k!(n-k)!) .'''
        n = self.t(n)
        k = self.t(k)
        return mp.factorial(n) / (mp.factorial(k) * mp.factorial(n - k))

# 3.8.3 Multinomial coefficient
    def multinomial(self, n, k):
        '''NOT IMPLEMENTED.'''
        raise Exception("NOT IMPLEMENTED")


# 3.8.4 Rising factorial (Pochhammer symbol)

    def rf(self, z, n):
        '''Returns the rising factorial (or Pochhammer symbol).'''
        z = self.t(z)
        n = self.t(n)
        return mp.rf(z, n)

    def rising_factorial(self, z, n):
        '''Returns the rising factorial (or Pochhammer symbol).'''
        z = self.t(z)
        n = self.t(n)
        return mp.rf(z, n)


# 3.8.5 Falling factorial

    def ff(self, z, n):
        '''Returns the falling factorial.'''
        z = self.t(z)
        n = self.t(n)
        return mp.ff(z, n)

    def falling_factorial(self, z, n):
        '''Returns the falling factorial.'''
        z = self.t(z)
        n = self.t(n)
        return mp.ff(z, n)


# 3.8.6 Double factorial

    def fac2(self, z):
        '''Returns the double factorial.'''
        z = self.t(z)
        return mp.fac2(z)

    def doublefactorial(self, z):
        '''Returns the double factorial.'''
        z = self.t(z)
        return mp.fac2(z)


# %%%  3.9 Gamma function and related functions

# 3.9.1 Gamma function

    def gamma(self, z):
        '''Returns the Gamma function.'''
        z = self.t(z)
        return mp.gamma(z)

    def gamma1pm1(self, z):
        '''Returns gamma(z+1)-1.'''
        z = self.t(z)
        return mp.gamma(z+1)-1


# 3.9.2 Reciprocal Gamma function

    def rgamma(self, z):
        '''Returns the Reciprocal Gamma function.'''
        z = self.t(z)
        return mp.rgamma(z)


# 3.9.3 Log-Gamma function

    def loggamma(self, z):
        '''Returns the Log-Gamma function.'''
        z = self.t(z)
        return mp.loggamma(z)

    def lgamma(self, z):
        '''Returns the Log-Gamma function.'''
        z = self.t(z)
        return mp.loggamma(z)


# 3.9.4 Beta function

    def beta(self, a, b):
        '''Returns the Beta function.'''
        a = self.t(a)
        b = self.t(b)
        return mp.beta(a, b)


# 3.9.5 Log-Beta function

    def logbeta(self, a, b):
        '''Returns the Log-Beta function.'''
        a = self.t(a)
        b = self.t(b)
        return mp.ln(mp.beta(a, b))


# 3.9.6 Ratio of gamma functions

    def gamma_ratio(self, a, b):
        '''Returns the ratio of gamma functions.'''
        a = self.t(a)
        b = self.t(b)
        return mp.gamma(a) / mp.gamma(b)


# 3.9.7 Gamma-delta ratio

    def gamma_delta_ratio(self, a, delta):
        '''Returns the Gamma-delta ratio.'''
        a = self.t(a)
        delta = self.t(delta)
        return mp.gamma(a) / mp.gamma(a + delta)


# 3.9.8 Catalan function

    def catalan_c(self, z):
        '''Returns the Catalan function.'''
        z = self.t(z)
        t = mp.gamma(z+1)
        return mp.gamma(2*z+1) / ((z+1)*t*t)







# %% 4 Statistical distributions


# %% 4.1 Introduction (only text)


# %% 4.2 Base class for random variables with univariate distribution functions
    # Implemented in dist_base.py


# %% 4.3 Base class for random variables with univariate continuous distribution
    # functions
    # Implemented in dist_base.py


# %% 4.4 Base class for random variables with univariate discrete distribution
    # functions
    # Implemented in dist_base.py



# %% 4.5 Closed form distributions, based on elementary functions


# 4.5.1 Arcsine Distribution

    def dist_arcsine(self, a, b):
        '''Arcsine distribution'''
        return ctx_arcsine(self, a, b)


# 4.5.2 Cauchy distribution

    def dist_cauchy(self, a, b):
        '''Cauchy distribution'''
        return ctx_cauchy(self, a, b)


# 4.5.3 Exponential distribution

    def dist_exponential(self, lambda1):
        '''Exponential distribution'''
        return ctx_exponential(self, lambda1)


# 4.5.4 Gumbel (Generalized Extreme Value distribution Type-I) distribution

    def dist_gumbel(self, a, b):
        '''Gumbel (Generalized Extreme Value distribution Type-I)
        distribution'''
        return ctx_gumbel(self, a, b)


# 4.5.5 Hyperexponential Distribution

    def dist_hyperexponential(self, w, l):
        '''Hyperexponential Distribution'''
        return ctx_hyperexponential(self, w, l)



# 4.5.6 Kumaraswamy distribution

    def dist_kumaraswamy(self, a, b):
        '''Kumaraswamy distribution'''
        return ctx_kumaraswamy(self, a, b)


# 4.5.7 Laplace distribution

    def dist_laplace(self, a, b):
        '''Laplace distribution'''
        return ctx_laplace(self, a, b)


# 4.5.8 Logistic distribution

    def dist_logistic(self, a, b):
        '''Logistic distribution'''
        return ctx_logistic(self, a, b)


# 4.5.9 Pareto distribution

    def dist_pareto(self, a, b):
        '''Pareto distribution'''
        return ctx_pareto(self, a, b)


# 4.5.10 Rayleigh distribution

    def dist_rayleigh(self, b):
        '''Rayleigh distribution'''
        return ctx_rayleigh(self, b)


# 4.5.11 Triangular Distribution

    def dist_triangular(self, a, b, c):
        '''Triangular Distribution'''
        return ctx_triangular(self, a, b, c)


# 4.5.12 Uniform distribution

    def dist_uniform(self, a, b):
        '''Uniform distribution'''
        return ctx_uniform(self, a, b)


# 4.5.13 Weibull distribution

    def dist_weibull(self, a, b):
        '''Weibull distribution'''
        return ctx_weibull(self, a, b)





# %% 4.6 Closed form distributions, based on the error function

# 4.6.1 Lévy distribution

    def dist_levy(self, a, b):
        '''Lévy distribution'''
        return ctx_levy(self, a, b)

# 4.6.2 Lognormal (Johnson SL) distribution

    def dist_lognormal(self, a, b):
        '''Lognormal (Johnson SL) distribution'''
        return ctx_lognormal(self, a, b)


# 4.6.3 Moyal Distribution

    def dist_moyal(self, a, b):
        '''Moyal Distribution'''
        return ctx_moyal(self, a, b)


# 4.6.4 Normal (Johnson SN) distribution

    def dist_normal(self, mu, sigma):
        '''Normal (Johnson SN) distribution'''
        return ctx_normal(self, mu, sigma)


# 4.6.5 Skew normal Distribution

    def dist_skewnormal(self, a, b, c):
        '''Skew normal Distribution'''
        return ctx_skewnormal(self, a, b, c)


# 4.6.6 Wald (or Inverse Gaussian) distribution

    def dist_wald(self, a, b):
        '''Wald (or Inverse Gaussian) distribution'''
        return ctx_wald(self, a, b)





# 4.6.13 Normal maximum distribution

    def dist_normal_max(self, k):
        '''Normal maximum distribution'''
        return ctx_normal_max(self, k)


# 4.6.14 Normal maximum modulus distribution

    def dist_normal_maxmod(self, k):
        '''Normal maximum modulus distribution'''
        return ctx_normal_maxmod(self, k)





# %% 4.7 Closed form distributions, based on the incomplete gamma function


# 4.7.1 Chi Distribution

    def dist_chi(self, n):
        '''Chi Distribution'''
        return ctx_chi(self, n)


# 4.7.2 Chi-Squared distribution

    def dist_chi2(self, n):
        '''Chi-Squared distribution'''
        return ctx_chi2(self, n)


# 4.7.3 Gamma (Pearson Type III) distribution

    def dist_gamma(self, a, b):
        '''Gamma (Pearson Type III) distribution'''
        return ctx_gamma(self, a, b)


# 4.7.4 Inverse chisquared distribution

    def dist_inverse_chi2(self, a, b):
        '''Inverse chisquared distribution'''
        return ctx_inverse_chi2(self, a, b)


# 4.7.5 Inverse Gamma (Pearson Type V) distribution

    def dist_inverse_gamma(self, a, b):
        '''Inverse Gamma (Pearson Type V) distribution'''
        return ctx_inverse_gamma(self, a, b)


# 4.7.6 Maxwell Distribution

    def dist_maxwell(self, b):
        '''Maxwell Distribution'''
        return ctx_maxwell(self, b)


# 4.7.7 Nakagami distribution

    def dist_nakagami(self, m, w):
        '''Nakagami distribution'''
        return ctx_nakagami(self, m, w)




# %% 4.8 Closed form distributions, based on the incomplete beta function

# 4.8.1 Beta (Pearson Type I and II) distribution

    def dist_beta(self, a, b):
        '''Beta (Pearson Type I and II) distribution'''
        return ctx_beta(self, a, b)


# 4.8.2 Central Fisher F distribution

    def dist_fisher_f(self, a, b):
        '''Central Fisher F distribution'''
        return ctx_fisher_f(self, a, b)


# 4.8.3 Student t (Pearson Type VII) distribution

    def dist_student_t(self, n):
        '''Student t (Pearson Type VII) distribution'''
        return ctx_student_t(self, n)






# %% 4.9 Noncentral distribution functions


# 4.9.1 Noncentral chi^2 distribution

    def dist_chi2_nc(self, df_, lambda1_):
        '''Noncentral Chi distribution'''
        return ctx_chi2_nc(self, df_, lambda1_)


# 4.9.2 Noncentral Student t distribution

    def dist_student_t_nc(self, n, delta):
        '''Noncentral Student t distribution'''
        return ctx_student_t_nc(self, n, delta)


# 4.9.3 Noncentral Fisher F distribution

    def dist_fisher_f_nc(self, m, n, lambda1):
        '''Noncentral Fisher F distribution'''
        return ctx_fisher_f_nc(self, m, n, lambda1)


# 4.9.4 Noncentral Beta Type I distribution

    def dist_beta_nc(self, a, b, lambda1):
        '''Noncentral Beta Type I distribution'''
        return ctx_beta_nc_type_I(self, a, b, lambda1)



# 4.9.7 Noncentral distribution of the sample correlation coefficient

    def dist_pearson_rho_nc(self, a, b):
        '''Noncentral distribution of the sample correlation coefficient'''
        return ctx_pearson_rho_nc(self, a, b)


# 4.9.8 Noncentral Beta Type II distribution

    def dist_logrv_beta_nc_type_II(self, a, b):
        '''Noncentral Beta Type II distribution'''
        return ctx_logrv_beta_nc_type_II(self, a, b)


# 4.9.9 Noncentral distribution (Type I) of Fisher’s R^2

    def dist_fisher_r2(self, a, b):
        '''Noncentral distribution (Type I) of Fisher’s R^2'''
        return ctx_fisher_r2(self, a, b)


# 4.9.10 Noncentral distribution (Type II) of Fisher’s R^2

    def dist_logrv_fisher_1mr2(self, a, b):
        '''Noncentral distribution (Type II) of Fisher’s R^2'''
        return ctx_logrv_fisher_1mr2(self, a, b)


# 4.9.11 Doubly non-central Student t distribution

    def dist_student_t_2nc(self, a, b):
        '''Doubly non-central Student t distribution'''
        return ctx_student_t_2nc(self, a, b)


# 4.9.12 Doubly non-central Fisher F distribution

    def dist_fisher_f_2nc(self, a, b):
        '''Doubly non-central Fisher F distribution'''
        return ctx_fisher_f_2nc(self, a, b)






# %% 4.10 Distributions related to multiple comparisons of means

# 4.10.1 Overview and literature


# 4.10.2 Normal maximum distribution, equicorrelated case

    def dist_nmax_rho(self, k, rho):
        '''Normal maximum distribution, equicorrelated case'''
        return ctx_nmax_corr(self, k, rho)


# 4.10.3 Normal maximum modulus distribution, equicorrelated case

    def dist_nmm_rho(self, k, rho):
        '''Normal maximum modulus distribution, rhoij = li*lj'''
        return ctx_nmm_corr(self, k, rho)



# 4.10.6 Normal range distribution

    def dist_normal_range(self, k):
        '''Normal range distribution'''
        return ctx_normal_range(self, k)



# 4.10.7 Studentized maximum distribution

    def dist_smax(self, k, n):
        '''Studentized maximum distribution'''
        return ctx_smax(self, k, n)


# 4.10.8 Studentized maximum modulus distribution

    def dist_smm(self, k, n):
        '''Studentized maximum modulus distribution'''
        return ctx_smm(self, k, n)


# 4.10.9 Distribution of Dunnett’s t, one-sided

    def dist_dunnett1_t(self, k, n, rho):
        '''Distribution of Dunnett’s t, one-sided'''
        return ctx_dunnett1_t(self, k, n, rho)


# 4.10.10 Distribution of Dunnett’s t, two-sided

    def dist_dunnett2_t(self, k, n, rho):
        '''Distribution of Dunnett’s t, two-sided'''
        return ctx_dunnett2_t(self, k, n, rho)


# 4.10.11 Distribution of Nair's t, one-sided

    def dist_nair_t(self, a, b):
        '''Distribution of Nair's t, one-sided'''
        return ctx_nair_t(self, a, b)


# 4.10.12 Distribution of Halperin’s t, two-sided

    def dist_halperin_t(self, a, b):
        '''Distribution of Halperin’s t, two-sided'''
        return ctx_halperin_t(self, a, b)


# 4.10.13 Distribution of Nelson’s h, two-sided

    def dist_halperin_t(self, a, b):
        '''Distribution of Halperin’s t, two-sided'''
        return ctx_halperin_t(self, a, b)


# 4.10.14 Studentized range distribution

    def dist_studentized_range(self, a, b):
        '''Studentized range distribution'''
        return ctx_studentized_range(self, a, b)





# %% 4.11 Distribution functions related to multivariate statistical analysis



# 4.11.1 Distribution of the negative logarithm of a betaproduct variable

    def dist_logrv_betaproduct(self, a, b):
        '''Distribution of the negative logarithm of a betaproduct variable'''
        return ctx_logrv_betaproduct(self, a, b)


# 4.11.2 Distribution of the product of independent beta variables

    def dist_betaproduct(self, a, b):
        '''Distribution of the product of independent beta variables'''
        return ctx_betaproduct(self, a, b)


# 4.11.3 Central distribution of Wilks' Lambda

    def dist_wilks_lambda(self, a, b):
        '''Central distribution of Wilks' Lambda'''
        return ctx_wilks_lambda(self, a, b)


# 4.11.4 Central distribution of Wilks' Lvc

    def dist_wilks_lambda(self, a, b):
        '''Central distribution of Wilks' Lvc'''
        return ctx_wilks_lambda(self, a, b)


# 4.11.5 Central distribution of Wilks' Lvcm

    def dist_wilks_lambda(self, a, b):
        '''Central distribution of Wilks' Lvc'''
        return ctx_wilks_lambda(self, a, b)


# 4.11.6 Wilks_ip distribution

    def dist_wilks_ip(self, a, b):
        '''Wilks_ip distribution'''
        return ctx_wilks_ip(self, a, b)


# 4.11.7 Wilks_iblocks distribution

    def dist_wilks_iblocks(self, a, b):
        '''Wilks_iblocks distribution'''
        return ctx_wilks_iblocks(self, a, b)


# 4.11.8 Mauchley distribution

    def dist_mauchley(self, a, b):
        '''Bartlett distribution'''
        return ctx_mauchley(self, a, b)


# 4.11.9 Box_nsame_cov distribution

    def dist_box_nsame_cov(self, a, b):
        '''Wilks_iblocks distribution'''
        return ctx_box_nsame_cov(self, a, b)


# 4.11.10 Distribution of Box’s test of equality of k covariance matrices, unequal
    # sample sizes

    def dist_box_cov(self, a, b):
        '''Distribution of Box’s test of equality of k covariance matrices,
        unequal sample sizes'''
        return ctx_box_cov(self, a, b)


# 4.11.11 Distribution of Box’s test for same multivariate normal distributions,
    # unequal sample sizes

    def dist_box_mvn(self, a, b):
        '''Distribution of Box’s test for same multivariate normal
        distributions, unequal sample sizes'''
        return ctx_box_mvn(self, a, b)


# 4.11.12 Distribution of the modified likelihood ratio test (LRT) for a given
    # covariance matrix

    def dist_lrt_s0(self, a, b):
        '''Distribution of the modified likelihood ratio test (LRT) for a given
        covariance matrix'''
        return ctx_lrt_s0(self, a, b)


# 4.11.13 Distribution of the modified likelihood ratio test (LRT) for a given
    # covariance matrix and mean vector

    def dist_lrt_x0_s0(self, a, b):
        '''Distribution of the modified likelihood ratio test (LRT) for a given
        covariance matrix and mean vector'''
        return ctx_lrt_x0_s0(self, a, b)


# 4.11.14 Central distribution of Roy’s largest root

    def dist_roy(self, a, b):
        '''Central distribution of Roy’s largest root'''
        return ctx_roy(self, a, b)


# 4.11.15 Central distribution of Pillai’s V

    def dist_pillai_v(self, a, b):
        '''Central distribution of Pillai’s V'''
        return ctx_pillai_v(self, a, b)


# 4.11.16 Central distribution of Hotelling’s T2

    def dist_hotelling_t2(self, a, b):
        '''Central distribution of Hotelling’s T2'''
        return ctx_hotelling_t2(self, a, b)


# 4.11.17 Noncentral Distribution of Wilks' Lambda: MANOVA

    def dist_wilks_lambda_glm(self, a, b):
        '''Noncentral Distribution of Wilks' Lambda: MANOVA'''
        return ctx_wilks_lambda_glm(self, a, b)


# 4.11.18 Noncentral Distribution of  Wilks' Lambda: Canonical Correlation

    def dist_wilks_lambda_corr(self, a, b):
        '''Noncentral Distribution of  Wilks' Lambda: Canonical Correlation'''
        return ctx_wilks_lambda_corr(self, a, b)





# %% 4.12 Miscellaneous continuous distributions


# 4.12.1 Boost: Kolmogorov-Smirnov distribution (limiting form)

    def dist_kolmogorov_smirnov():
        '''Bernoulli distribution'''
        return dist_kolmogorov_smirnov(self, p)


# 4.12.2 Boost: Landau Distribution

    def dist_landau():
        '''Landau Distribution'''
        return dist_landau(self, p)


# 4.12.3 Boost: Holtsmark distribution

    def dist_holtsmark():
        '''Landau Distribution'''
        return dist_holtsmark(self, p)


# 4.12.4 Boost: Map-Airy distribution

    def dist_mapairy():
        '''Landau Distribution'''
        return dist_mapairy(self, p)


# 4.12.5 Boost: Saspoint5 distribution

    def dist_saspoint5():
        '''Landau Distribution'''
        return dist_saspoint5(self, p)





# %% 4.13 Elementary discrete (lattice) distributions


# 4.13.1 Bernoulli distribution

    def dist_bernoulli(self, p):
        '''Bernoulli distribution'''
        return ctx_bernoulli(self, p)


# 4.13.2 Geometric distribution

    def dist_geometric(self, p):
        '''Geometric distribution'''
        return ctx_geometric(self, p)


# 4.13.3 Poisson distribution

    def dist_poisson(self, mu):
        '''Poisson distribution'''
        return ctx_poisson(self, mu)


# 4.13.4 Binomial distribution

    def dist_binomial(self, n, p):
        '''Binomial distribution'''
        return ctx_binomial(self, n, p)


# 4.13.5 Negative binomial distribution

    def dist_negbinomial(self, r, p):
        '''Negative binomial distribution'''
        return ctx_negative_binomial(self, r, p)


# 4.13.6 Classical hypergeometric distribution

    def dist_hypergeometric(self, n, K, N):
        '''Classical hypergeometric distribution'''
        return ctx_hypergeometric(self, n, K, N)





# %% 4.14 Discrete (lattice) distributions related to (stratified) rank tests


# 4.14.1 Wilcoxon signed rank T distribution, continuous data

    def dist_wilcoxon(self, a, b):
        '''Wilcoxon signed rank T distribution, continuous data'''
        return ctx_wilcoxon(self, a, b)



# 4.14.3 Mann-Whitney U distribution, continuous data

    def dist_mann_whitney_u(self, a, b):
        '''Mann-Whitney U distribution, continuous data'''
        return ctx_mann_whitney_u(self, a, b)


# 4.14.4 Noncentral Mann-Whitney U distribution, Lehmann alternatives

    def dist_mann_whitney_u_lehmann(self, a, b):
        '''Noncentral Mann-Whitney U distribution, Lehmann alternatives'''
        return ctx_mann_whitney_u_lehmann(self, a, b)


# 4.14.5 Noncentral Mann-Whitney U distribution, Milton alternatives

    def dist_mann_whitney_u_milton(self, a, b):
        '''Noncentral Mann-Whitney U distribution, Milton alternatives'''
        return ctx_mann_whitney_u_milton(self, a, b)


# 4.14.6 Kendall’s tau distribution, continuous data

    def dist_kendall_tau(self, a, b):
        '''Kendall’s tau distribution, continuous data'''
        return ctx_kendall_tau(self, a, b)


# 4.14.7 Jonckheere-Terpsta S distribution, continuous data

    def dist_jterpsta_s(self, a, b):
        '''Jonckheere-Terpsta S distribution, continuous data'''
        return ctx_jterpsta_s(self, a, b)


# 4.14.8 Generalized Page L distribution, continuous data

    def dist_page_l(self, a, b):
        '''Generalized Page L distribution, continuous data'''
        return ctx_page_l(self, a, b)


# 4.14.9 Noncentral generalized Page L distribution, Milton alternatives

    def dist_page_l_nc_milton(self, a, b):
        '''Noncentral generalized Page L distribution, Milton alternatives'''
        return ctx_page_l_nc_milton(self, a, b)


# %% 4.15 Discrete (non-lattice) distributions related to rank tests

# 4.15.1 Cochran-Friedman-Quade distribution

    def dist_friedman(self, a, b):
        '''Cochran-Friedman-Quade distribution'''
        return ctx_friedman(self, a, b)


# 4.15.2 Kruskal_Wallis distribution

    def dist_kruskal_wallis(self, a, b):
        '''Kruskal_Wallis distribution'''
        return ctx_kruskal_wallis(self, a, b)















# 4.1.5 Standard normal density function

    def ndens(self, z):
        '''Returns the Standard normal density function.'''
        z = self.t(z)
        a = mp.exp(-0.5*z*z)/mp.sqrt(2*mp.pi)
        return a


# 4.1.6 Standard normal cumulative distribution function

    def ndis(self, x):
        '''Returns the Standard normal cumulative distribution function.'''
        x = self.t(x)
        a = 0.5 * mp.erfc(-x/mp.sqrt(mp.mpf(2)))
        return a


# 4.1.7 Standard normal percentage point function

    def ndis_inv(self, q):
        '''Returns the Standard normal percentage point function.'''
        q = self.t(q)
        a = -mp.sqrt(2) * self.real_erfinv(2*q)
        return a

    def ndisx(self, L, R):
        '''Returns the Standard normal percentage point function.'''
        return ctxm.ndisx_erf(self, L, R)

    def cplxerfc(self, z):
        '''Returns the complex error function.'''
        z = self.t(z)
        x = self.real(z)
        if x < 0:
            y = -z
            return mp.erfc(y)
        else:
            return mp.erfc(z)

#    def cplxerfc2(self, z):
#        z = self.t(z)
#        res = arb().erfc(z)
#        res = self.t(res)
#        return res

    def cplxndis(self, z):
        '''Returns the complex standard normal percentage point function.'''
        # x = mp.mpf(x)
        z = self.t(z)
        a = 0.5 * self.cplxerfc(-z/mp.sqrt(mp.mpf(2)))
        return a

#    def cplxndis2(self, z):
#        #x = mp.mpf(x)
#        z = self.t(z)
#        x = 0.5 * arb().erfc(-z/mp.sqrt(mp.mpf(2)))
#        res = self.t(x)
#        return res


# %%% 4.2 Incomplete gamma functions for non-negative real arguments and
    # parameters




# 4.2.6 Inverse of the real lower normalised incomplete gamma function

    def real_gamma_p_inv(self, a, p, **kwargs):
        '''Returns the Inverse of the real lower normalised incomplete gamma
        function.'''
        a = self.t(a)
        p = self.t(p)
        return ctxm.real_gamma_p_inv(self, a, p, **kwargs)


# 4.2.7 Inverse of the real upper normalised incomplete gamma function

    def real_gamma_q_inv(self, a, q, **kwargs):
        '''Returns the Inverse of the real upper normalised incomplete gamma
        function.'''
        a = self.t(a)
        q = self.t(q)
        return ctxm.real_gamma_q_inv(self, a, q, **kwargs)


# 4.2.10 Derivative of the incomplete gamma function

    def gamma_p_prime(self, a, x):
        '''Returns the Derivative of the incomplete gamma function.'''
        a = self.t(a)
        x = self.t(x)
        return self.exp(-x) * self.power(x, a-1) / self.gamma(a)


# %%%  4.3 Incomplete beta functions for non-negative real arguments and
    # parameters

# 4.3.1 Non-normalised incomplete beta function

    def real_beta3(self, a, b, x, **kwargs):
        '''Returns the Non-normalised incomplete beta function.'''
        res = self.real_ibeta(a, b, x, **kwargs)
        return res * self.beta(a, b)


# 4.3.2 Non-normalised complement of the incomplete beta function

    def real_betac(self, a, b, x, **kwargs):
        '''Returns the Non-normalised complement of the incomplete beta
        function.'''
        res = self.real_ibetac(a, b, x, **kwargs)
        return res * self.beta(a, b)


# 4.3.3 Normalised incomplete beta function

    def real_ibeta(self, a, b, x, **kwargs):
        '''Returns the Normalised incomplete beta function.'''
        a = self.t(a)
        b = self.t(b)
        x = self.t(x)
        return ctxm.real_ibeta(self, a, b, x, **kwargs)


# 4.3.4 Normalised complementory incomplete beta function

    def real_ibetac(self, a, b, x, **kwargs):
        '''Returns the Normalised complementory incomplete beta function.'''
        a = self.t(a)
        b = self.t(b)
        x = self.t(x)
        return ctxm.real_ibetac(self, a, b, x, **kwargs)


# 4.3.5 Inverse of the real normalised incomplete beta function

    def real_ibeta_inv(self, a, b, prob, **kwargs):
        '''Returns the Inverse of the real normalised incomplete beta
        function.'''
        a = self.t(a)
        b = self.t(b)
        prob = self.t(prob)
        return ctxm.real_ibeta_inv(self, a, b, prob, **kwargs)

    def betadisx(self, LeftTail, Righttail, a, b, **kwargs):
        '''Returns the Inverse of the real normalised incomplete beta
        function.'''
        a = self.t(a)
        b = self.t(b)
        LeftTail = self.t(LeftTail)
        x = ctxm.real_ibeta_inv(self, a, b, LeftTail, **kwargs)
        return x, 1-x


# 4.3.6 Inverse of the real normalised complementary incomplete beta function

    def real_ibetac_inv(self, a, b, prob, **kwargs):
        '''Returns the IInverse of the real normalised complementary incomplete
        beta function.'''
        a = self.t(a)
        b = self.t(b)
        prob = self.t(prob)
        return ctxm.real_ibetac_inv(self, a, b, prob, **kwargs)


# 4.3.11 Derivative of the incomplete beta function

    def real_ibeta_derivative(self, a, b, x):
        '''Returns the Derivative of the incomplete beta function.'''
        a = self.t(a)
        b = self.t(b)
        x = self.t(x)
        return self.power(x, a-1) * self.power(1-x, b-1) / self.beta(a, b)

    def betadis(self, a, b, q, p):
        '''Returns the incomplete beta function (L, R).'''
        L, R = ctxm.betadis(self, a, b, q, p)
        return L, R

    def betadis3(self, a, b, q, p):
        '''Returns the incomplete beta function (L, R, density).'''
        L, R, density = ctxm.betadis3(self, a, b, q, p)
        return L, R, density



# %% 05 Numerical calculus

# %%%  14.1 Polynomials

# 14.1.1 Polynomial evaluation

    def polyval(self, coeffs, x, derivative=False):
        '''Returns the value of a polynomial with coefficients coeff at x'''
        res = mp.polyval(coeffs, x, derivative)
        return res

# 14.1.2 Polynomial roots
    def polyroots(self, coeffs, maxsteps=50, cleanup=True, extraprec=10,
                  error=False, roots_init=None):
        '''Computes all roots (real or complex) of a given polynomial'''
        res = mp.polyroots(coeffs, maxsteps, cleanup, extraprec, error,
                           roots_init)
        return res


# %%%  14.2 Rootfinder

# 14.2.1 Root-finding

    def findroot(self, f, x0, solver='secant', tol=None, verbose=False,
                 verify=True, **kwargs):
        '''Find a solution to 𝑓(𝑥) = 0, using x0 as starting point or
        interval for x.'''
        res = mp.findroot(f, x0, solver, tol, verbose, verify, **kwargs)
        return res




# %%%  14.3 Sums, products, limits and extrapolation

# 14.3.1 Summation of infinite series

    def nsum(self, f, *intervals, **options):
        '''Summation of infinite series'''
        res = mp.nsum(f, *intervals, **options)
        return res


# 14.3.2 Summation using the Euler-Maclaurin formula

    def sumem(self, f, interval, tol=None, reject=10, integral=None,
              adiffs=None, bdiffs=None, verbose=False, error=False,
              _fast_abort=False):
        '''Summation using the Euler-Maclaurin formula'''
        res = mp.sumem(f, interval, tol, reject, integral, adiffs, bdiffs,
                       verbose, error, _fast_abort)
        return res


# 14.3.3 Summation using the Abel-Plana formula

    def sumap(self, f, interval, integral=None, error=False):
        '''Summation using the Abel-Plana formula'''
        res = mp.sumap(f, interval, integral, error)
        return res


# 14.3.4 Products

    def nprod(self, f, interval, nsum=False, **kwargs):
        '''Products'''
        res = mp.nprod(f, interval, nsum, **kwargs)
        return res


# 14.3.5 Limits, general

    def limit(self, f, x, direction=1, exp=False, **kwargs):
        '''Limits, general'''
        res = mp.limit(f, x, direction, exp, **kwargs)
        return res


# 14.3.6 Richardson extrapolation

    def richardson(self, seq):
        '''Richardson extrapolation'''
        res = mp.richardson(seq)
        return res


# 14.3.7 Shanks extrapolation

    def shanks(self, seq, table=None, randomized=False):
        '''Shanks extrapolation'''
        res = mp.shanks(seq, table, randomized)
        return res


# 14.3.8 Levin extrapolation

    def levin(self, method='levin', variant='u'):
        '''Levin extrapolation'''
        res = mp.levin(method, variant)
        return res


# 14.3.9 Cohan alternating extrapolation

    def cohen_alt(self):
        '''Cohan alternating extrapolation'''
        res = mp.cohen_alt()
        return res


# %%%  14.4 Numerical differentiation and ordinary differential equations

# 14.4.1 Numerical derivatives

    def diff(self, f, x, n=1, **options):
        '''Numerical derivatives'''
        res = mp.diff(f, x, n, **options)
        return res


# 14.4.2 Nth derivative

    def diffs(self, f, x, n=None, **options):
        '''Nth derivative'''
        res = mp.diffs(f, x, n, **options)
        return res


# 14.4.3 Forward difference

# 14.4.4 Generating a sequence of derivatives


# 14.4.5 Composition of derivatives

    def diffs_prod(self, factors):
        '''Composition of derivatives'''
        res = mp.diffs_prod(factors)
        return res


# 14.4.6 Composition of exponential of derivatives

    def diffs_exp(self, fdiffs):
        '''Composition of exponential of derivatives'''
        res = mp.diffs_exp(fdiffs)
        return res


# 14.4.7 Fractional derivatives / differintegration

    def differint(self, f, x, n=1, x0=0):
        '''Fractional derivatives / differintegration'''
        res = mp.differint(f, x, n, x0)
        return res


# 14.4.8 Solving the ODE initial value problem

    def odefun(self, F, x0, y0, tol=None, degree=None, method='taylor',
               verbose=False):
        '''Solving the ODE initial value problem'''
        res = mp.odefun(F, x0, y0, tol, degree, method, verbose)
        return res


# %%%  14.5 Numerical integration





# 14.5.1 Standard quadrature

    def quad(self, f, *points, **kwargs):
        '''Standard quadrature'''
        res = mp.quad(f, *points, **kwargs)
        return res


# 14.5.2 Doubly exponential quadrature

# 14.5.3 Gauss-Legendre quadrature


# 14.5.4 Quadrature with subdivision

    def quadsubdiv(self, f, interval, tol=None, maxintervals=None,  **kwargs):
        '''Quadrature with subdivision'''
        res = mp.quadsubdiv(f, interval, tol, maxintervals, **kwargs)
        return res


# 14.5.5 Quadrature of oscillatory functions

    def quadosc(self, f, interval, omega=None, period=None, zeros=None):
        '''Quadrature of oscillatory functions'''
        res = mp.quadosc(f, interval, omega, period, zeros)
        return res


# %%%  14.6 Numerical inverse Laplace transform

# 14.6.1 Standard inverse Laplace transform

    def invertlaplace(self, f, t, **kwargs):
        '''Standard inverse Laplace transform'''
        res = mp.invertlaplace(f, t, **kwargs)
        return res


# 14.6.2 Talbot method: inverse Laplace transform


# 14.6.3 Stehfest method: inverse Laplace transform


# 14.6.4 de Hoog, Knight, and Stokes method: inverse Laplace transform


# %%%  14.7 Function approximation


# 14.7.1 Taylor series

    def taylor(self, f, x, n, **options):
        '''Taylor series'''
        res = mp.taylor(f, x, n, **options)
        return res


# 14.7.2 Pade approximation

    def pade(self, a, L, M):
        '''Taylor series'''
        res = mp.pade(a, L, M)
        return res


# 14.7.3 Chebyshev approximation

    def chebyfit(self, f, interval, N, error=False):
        '''Taylor series'''
        res = mp.chebyfit(f, interval, N, error)
        return res


# 14.7.4 Fourier series

    def fourier(self, f, interval, N):
        '''Fourier series'''
        res = mp.fourier(f, interval, N)
        return res

# 14.7.5 Fourier series evaluation
    def fourierval(self, series, interval, x):
        '''Fourier series evaluation'''
        res = mp.fourierval(series, interval, x)
        return res


# %%%  14.8 Number identification


# 14.8.1 Constant recognition

    def pslq(self, x, tol=None, maxcoeff=1000, maxsteps=100, verbose=False):
        '''Constant recognition'''
        res = mp.pslq(x, tol, maxcoeff, maxsteps, verbose)
        return res


# 14.8.2 Algebraic identification

    def findpoly(self, x, n=1, **kwargs):
        '''Algebraic identification'''
        res = mp.findpoly(x, n, **kwargs)
        return res


# 14.8.3 Integer relations (PSLQ)

    def identify(self, x, constants=[], tol=None, maxcoeff=1000, full=False,
                 verbose=False):
        '''Integer relations (PSLQ)'''
        res = mp.identify(x, constants, tol, maxcoeff, full, verbose)
        return res






# %% 16 Inferential statistics

# 16.1 Basic classical statistical tests for 1 sample

# 16.1.1 Student t-test for 1 sample: tests (p-values)

    def student_t_1sample_test(self, n, mu0, mean, std, alpha=0.05, **kwargs):
        '''Returns results for Student’s t-test for 1 sample (tests and CI)'''
        return stat.student_t_1sample_test(self, n, mu0, mean, std, alpha, \
            **kwargs)


    def student_t_1sample_power(self, n, mu0, mean, std, alpha=0.05, **kwargs):
        '''Returns results for Student’s t-test for 1 sample (power)'''
        return stat.student_t_1sample_power(self, n, mu0, mean, std, alpha, \
            **kwargs)


    def student_t_1sample_samplesize(self, mu0, mean, std, alpha=0.05, \
        beta=0.10, **kwargs):
        '''Returns results for Student’s t-test for 1 sample (power)'''
        return stat.student_t_1sample_samplesize(self, mean, mu0, std, alpha, \
            beta, **kwargs)



# 16.2 Basic classical statistical tests for 2 independent sample (stratified)

# 16.2.1 Student t-test for 2 independent samples: tests (p-values)

    def student_t_2isamples_test(self, n1, n2, mean1, mean2, stdev1, stdev2, alpha=0.05, **kwargs):
        '''Returns results for Student’s t-test for 2 independent samples'''
        return stat.student_t_2isamples_test(self, n1, n2, mean1, mean2, stdev1, stdev2, alpha, **kwargs)




# 16.3 Basic classical statistical tests for 2 correlated sample

# 16.3.1 Student t-test for 2 correlated samples: tests (p-values)

    def student_t_2csamples_test(self, n, mean1, mean2, stdev1, stdev2, rho, alpha=0.05, **kwargs):
        '''Returns results for Student’s t-test for 2 correlated samples'''
        return stat.student_t_2csamples_test(self, n, mean1, mean2, stdev1, stdev2, rho, alpha, **kwargs)




# 16.4 Anova, orthogonal polynomials, and AOM

# 16.4.1 Anova: tests (p-values)

    def anova_test(self, n, mean, stdev, alpha=0.05, **kwargs):
        '''Returns results for Anova'''
        return stat.anova_test(self, n, mean, stdev, alpha, **kwargs)



# 16.5 Multiple comparisons of means

# 16.5.1 Scheffe-test: tests (p-values)

    def scheffe_test(self, n, mean, stdev, alpha=0.05, **kwargs):
        '''Returns results for the Scheffe-test'''
        return stat.scheffe_test(self, n, mean, stdev, alpha, **kwargs)




# 16.6 Nonparametric statistical tests, 1 or 2 samples

# 16.6.1 sign-test: tests (p-values)

    def sign_test(self, n, mean1, mean2, std, alpha=0.05, **kwargs):
        '''Returns results for the sign-test'''
        return stat.sign_test(self, n, mean1, mean2, std, alpha, **kwargs)




# 16.7 Nonparametric statistical tests, k samples

# 16.6.1 Jonckheere-Terpsta S test: tests (p-values)

    def jterpsta_test(self, n, mean1, mean2, std, alpha=0.05, **kwargs):
        '''Returns results for the jterpsta_test'''
        return stat.jterpsta_test(self, n, mean1, mean2, std, alpha, **kwargs)




# 16.8 Multivariate statistical tests

# 16.8.1 Multiple linear regression: tests (p-values)

    def multlinreg_test(self, n, mean1, mean2, std, alpha=0.05, **kwargs):
        '''Returns results for multiple linear regression'''
        return stat.multlinreg_test(self, n, mean1, mean2, std, alpha, **kwargs)


## Text
## Text
## Text
## Text
## Text
## Text
## Text
## Text
## Text
## Text
## Text







# %% 08 Elliptic functions and integrals


# %%%  8.1 Carlson symmetric elliptic integrals

# 8.1.1 Carlson symmetric elliptic integral of the first kind, 𝑅𝐹 (𝑥, 𝑦, 𝑧)

    def elliptic_rf(self, x, y, z):
        '''Carlson symmetric elliptic integral of the first kind,
        𝑅𝐹 (𝑥, 𝑦, 𝑧)'''
        x = self.t(x)
        y = self.t(y)
        z = self.t(z)
        return mp.elliprf(x, y, z)

# 8.1.2 Carlson completely symmetric elliptic integral of the second kind,
    # 𝑅𝐺(𝑥, 𝑦, 𝑧)

    def elliptic_rg(self, x, y, z):
        '''Carlson completely symmetric elliptic integral of the second kind,
        𝑅𝐺(𝑥, 𝑦, 𝑧)'''
        x = self.t(x)
        y = self.t(y)
        z = self.t(z)
        return mp.elliprg(x, y, z)

# 8.1.3 Carlson symmetric elliptic integral of the third kind, 𝑅𝐽 (𝑥, 𝑦, 𝑧, 𝑝)

    def elliptic_rj(self, x, y, z, p):
        '''Carlson symmetric elliptic integral of the third kind,
        𝑅𝐽 (𝑥, 𝑦, 𝑧, 𝑝)'''
        x = self.t(x)
        y = self.t(y)
        z = self.t(z)
        p = self.t(p)
        return mp.elliprj(x, y, z, p)

# 8.1.4 Carlson symmetric elliptic integral of the second kind, 𝑅𝐷(𝑥, 𝑦, 𝑧)

    def elliptic_rd(self, x, y, z):
        '''Carlson symmetric elliptic integral of the second kind,
        𝑅𝐷(𝑥, 𝑦, 𝑧)'''
        x = self.t(x)
        y = self.t(y)
        z = self.t(z)
        return mp.elliprd(x, y, z)

# 8.1.5 Carlson degenerate symmetric elliptic integral of the first kind,
    # 𝑅𝐶(𝑥, 𝑦)

    def elliptic_rc(self, x, y):
        '''Carlson degenerate symmetric elliptic integral of the first kind,
        𝑅𝐶(𝑥, 𝑦)'''
        x = self.t(x)
        y = self.t(y)
        return mp.elliprc(x, y)



# %%%  8.2 Legendre elliptic integrals (elliptic parameter 𝑚)


# 8.2.2 Legendre complete elliptic integral of the first kind, 𝐾(m)

    def m_elliptic_k(self, m):
        '''Legendre complete elliptic integral of the first kind, 𝐾(m)'''
        m = self.t(m)
        return mp.ellipk(m)

# 8.2.3 Legendre complete elliptic integral of the second kind, 𝐸(m)

    def m_elliptic_e(self, m):
        '''Legendre complete elliptic integral of the second kind, 𝐸(m)'''
        m = self.t(m)
        return mp.ellipe(m)

# 8.2.4 Legendre complete elliptic integral of the third kind, Π(𝑛, m)

    def m_elliptic_pi(self, n, m):
        '''Legendre complete elliptic integral of the third kind, Π(𝑛, m)'''
        n = self.t(n)
        m = self.t(m)
        return mp.ellippi(n, m)

# 8.2.5 Legendre incomplete elliptic integral of the first kind, 𝐹(𝜑, m)

    def m_elliptic_f(self, phi, m):
        '''Legendre incomplete elliptic integral of the first kind, 𝐹(𝜑, m)'''
        phi = self.t(phi)
        m = self.t(m)
        return mp.ellipf(phi, m)

# 8.2.6 Legendre incomplete elliptic integral of the second kind, 𝐸(𝜑, m)

    def m_elliptic_e_inc(self, phi, m):
        '''Legendre incomplete elliptic integral of the second kind, 𝐸(𝜑, m)'''
        phi = self.t(phi)
        m = self.t(m)
        return mp.ellipe(phi, m)

# 8.2.7 Legendre incomplete elliptic integral of the third kind, Π(𝑛, 𝜑, m)

    def m_elliptic_pi_inc(self, n, phi, m):
        '''Legendre incomplete elliptic integral of the third kind,
         Π(𝑛, 𝜑, m)'''
        n = self.t(n)
        phi = self.t(phi)
        m = self.t(m)
        return mp.ellippi(n, phi, m)



# %%%  8.3 Legendre elliptic integrals (elliptic parameter 𝑘)


# 8.3.1 Legendre complete elliptic integral of the first kind, 𝐾(𝑘)

    def elliptic_k(self, k):
        '''Legendre complete elliptic integral of the first kind, 𝐾(𝑘)'''
        m = self.t(k); m = m*m
        return mp.ellipk(m)

# 8.3.2 Legendre complete elliptic integral of the second kind, 𝐸(𝑘)

    def elliptic_e(self, k):
        '''Legendre complete elliptic integral of the second kind, 𝐸(𝑘)'''
        m = self.t(k); m = m*m
        return mp.ellipe(m)

# 8.3.3 Legendre complete elliptic integral of the third kind, Π(𝑛, 𝑘)

    def elliptic_pi(self, n, k):
        '''Legendre complete elliptic integral of the third kind, Π(𝑛, 𝑘)'''
        n = self.t(n)
        m = self.t(k); m = m*m
        return mp.ellippi(n, m)

# 8.3.4 Legendre incomplete elliptic integral of the first kind, 𝐹(𝜑, 𝑘)

    def elliptic_f(self, phi, k):
        '''Legendre incomplete elliptic integral of the first kind, 𝐹(𝜑, 𝑘)'''
        phi = self.t(phi)
        m = self.t(k); m = m*m
        return mp.ellipf(phi, m)

# 8.3.5 Legendre incomplete elliptic integral of the second kind, 𝐸(𝜑, 𝑘)

    def elliptic_e_inc(self, phi, k):
        '''Legendre incomplete elliptic integral of the second kind, 𝐸(𝜑, 𝑘)'''
        phi = self.t(phi)
        m = self.t(k); m = m*m
        return mp.ellipe(phi, m)

# 8.3.6 Legendre incomplete elliptic integral of the third kind, Π(𝑛, 𝜑, 𝑘)

    def elliptic_pi_inc(self, n, phi, k):
        '''Legendre incomplete elliptic integral of the third kind,
         Π(𝑛, 𝜑, 𝑘)'''
        n = self.t(n)
        phi = self.t(phi)
        m = self.t(k); m = m*m
        return mp.ellippi(n, phi, m)


# 8.3.7 Jacobi Zeta function, 𝑍(𝜑, 𝑘)

    def jacobi_zeta(self, phi, k):
        '''Jacobi Zeta function, 𝑍(𝜑, 𝑘)'''
        phi = self.t(phi)
        k = self.t(k);
        return self.elliptic_e_inc(phi, k)
        - (self.elliptic_e(k)*self.elliptic_f(phi, k)) / self.elliptic_k(k)

# 8.3.8 Heuman’s Lambda function, Λ(𝜑, 𝑘)

    def heuman_lambda(self, phi, k):
        '''Heuman’s Lambda function, Λ(𝜑, 𝑘)'''
        phi = self.t(phi)
        k = self.t(k); k1 = self.sqrt(1-k*k)
        res = self.elliptic_f(phi, k1)/self.elliptic_k(k1)
        res = res + 2*self.elliptic_k(k) * self.jacobi_zeta(phi, k1)/self.pi()
        return res





# %%%  8.4 Jacobi elliptic functions

# 8.4.0 Jacobi elliptic functions, general form

    def ellipfun(self, kind, u=None, m=None, q=None, k=None, tau=None):
        '''Jacobi elliptic functions, general form'''
        return mp.ellipfun(kind, u, m, q, k, tau)

# 8.4.1 Jacobi elliptic function sn

    def jacobi_sn(self, u, k):
        '''Jacobi elliptic function sn'''
        u = self.t(u)
        k = self.t(k)
        res = mp.ellipfun('sn', u, k=k)
        if (self.imag(u) == 0) and (self.imag(k) == 0):
            res = self.real(res)
        return res


# 8.4.2 Jacobi elliptic function cn

    def jacobi_cn(self, u, k):
        '''Jacobi elliptic function cn'''
        u = self.t(u)
        k = self.t(k)
        res = mp.ellipfun('cn', u, k=k)
        if (self.imag(u) == 0) and (self.imag(k) == 0):
            res = self.real(res)
        return res


# 8.4.3 Jacobi elliptic function dn

    def jacobi_dn(self, u, k):
        '''Jacobi elliptic function dn'''
        u = self.t(u)
        k = self.t(k)
        res = mp.ellipfun('dn', u, k=k)
        if (self.imag(u) == 0) and (self.imag(k) == 0):
            res = self.real(res)
        return res


# 8.4.4 Jacobi elliptic function ns

    def jacobi_ns(self, u, k):
        '''Jacobi elliptic function ns'''
        u = self.t(u)
        k = self.t(k)
        res = mp.ellipfun('ns', u, k=k)
        if (self.imag(u) == 0) and (self.imag(k) == 0):
            res = self.real(res)
        return res


# 8.4.5 Jacobi elliptic function nc

    def jacobi_nc(self, u, k):
        '''Jacobi elliptic function nc'''
        u = self.t(u)
        k = self.t(k)
        res = mp.ellipfun('nc', u, k=k)
        if (self.imag(u) == 0) and (self.imag(k) == 0):
            res = self.real(res)
        return res


# 8.4.6 Jacobi elliptic function nd

    def jacobi_nd(self, u, k):
        '''Jacobi elliptic function nd'''
        u = self.t(u)
        k = self.t(k)
        res = mp.ellipfun('nd', u, k=k)
        if (self.imag(u) == 0) and (self.imag(k) == 0):
            res = self.real(res)
        return res


# 8.4.7 Jacobi elliptic function sc

    def jacobi_sc(self, u, k):
        '''Jacobi elliptic function sc'''
        u = self.t(u)
        k = self.t(k)
        res = mp.ellipfun('sc', u, k=k)
        if (self.imag(u) == 0) and (self.imag(k) == 0):
            res = self.real(res)
        return res


# 8.4.8 Jacobi elliptic function sd

    def jacobi_sd(self, u, k):
        '''Jacobi elliptic function sd'''
        u = self.t(u)
        k = self.t(k)
        res = mp.ellipfun('sd', u, k=k)
        if (self.imag(u) == 0) and (self.imag(k) == 0):
            res = self.real(res)
        return res


# 8.4.9 Jacobi elliptic function dc

    def jacobi_dc(self, u, k):
        '''Jacobi elliptic function dc'''
        u = self.t(u)
        k = self.t(k)
        res = mp.ellipfun('dc', u, k=k)
        if (self.imag(u) == 0) and (self.imag(k) == 0):
            res = self.real(res)
        return res


# 8.4.10 Jacobi elliptic function ds

    def jacobi_ds(self, u, k):
        '''Jacobi elliptic function ds'''
        u = self.t(u)
        k = self.t(k)
        res = mp.ellipfun('ds', u, k=k)
        if (self.imag(u) == 0) and (self.imag(k) == 0):
            res = self.real(res)
        return res


# 8.4.11 Jacobi elliptic function cs

    def jacobi_cs(self, u, k):
        '''Jacobi elliptic function cs'''
        u = self.t(u)
        k = self.t(k)
        res = mp.ellipfun('cs', u, k=k)
        if (self.imag(u) == 0) and (self.imag(k) == 0):
            res = self.real(res)
        return res


# 8.4.12 Jacobi elliptic function cd

    def jacobi_cd(self, u, k):
        '''Jacobi elliptic function cd'''
        u = self.t(u)
        k = self.t(k)
        res = mp.ellipfun('cd', u, k=k)
        if (self.imag(u) == 0) and (self.imag(k) == 0):
            res = self.real(res)
        return res





# %%%  8.5 Jacobi theta functions

    def jtheta(self, n, z, q, derivative=0):
        '''Jacobi theta functions, general form'''
        n = int(n)
        z = self.t(z)
        q = self.t(q)
        return mp.jtheta(n, z, q, derivative)


# 8.5.1 Jacobi theta1 function

    def jacobi_theta1(self, z, q):
        '''Jacobi theta1 function'''
        return self.jtheta(1, z, q)


# 8.5.2 Jacobi theta2 function

    def jacobi_theta2(self, z, q):
        '''Jacobi theta2 function'''
        return self.jtheta(2, z, q)


# 8.5.3 Jacobi theta3 function

    def jacobi_theta3(self, z, q):
        '''Jacobi theta3 function'''
        return self.jtheta(3, z, q)


# 8.5.4 Jacobi theta4 function

    def jacobi_theta4(self, z, q):
        '''Jacobi theta4 function'''
        return self.jtheta(4, z, q)



# %%%  8.6 Conversions of parameters of elliptic functions

# 8.6.1 Elliptic nome q

    def qfrom(self, q=None, m=None, k=None, tau=None, qbar=None):
        '''Elliptic nome q'''
        return mp.qfrom(q, m, k, tau, qbar)

# 8.6.2 Number-theoretic nome qbar

    def qbarfrom(self, q=None, m=None, k=None, tau=None, qbar=None):
        '''Number-theoretic nome qbar'''
        return mp.qbarfrom(q, m, k, tau, qbar)

# 8.6.3 Elliptic parameter m

    def mfrom(self, q=None, m=None, k=None, tau=None, qbar=None):
        '''Elliptic parameter m'''
        return mp.mfrom(q, m, k, tau, qbar)

# 8.6.4 Elliptic modulus k

    def kfrom(self, q=None, m=None, k=None, tau=None, qbar=None):
        '''Elliptic modulus k'''
        return mp.kfrom(q, m, k, tau, qbar)

# 8.6.5 Elliptic half-period ratio tau

    def taufrom(self, q=None, m=None, k=None, tau=None, qbar=None):
        '''Elliptic modulus k'''
        return mp.taufrom(q, m, k, tau, qbar)


# 8.6.6 Elliptic lattice roots in terms of Elliptic period ratio 𝜏

    def elliptic_roots_from_tau(self, tau):
        '''Elliptic lattice roots in terms of Elliptic period ratio 𝜏'''
        tau = self.t(tau)
        if self.imag(tau) <= 0:
            raise Exception("imaginary part needs to be > 0")
        p = self.pi
        q = self.exp(1j * p * tau)
        a = self.jtheta(2, 0, q)
        b = self.jtheta(3, 0, q)
        c = self.jtheta(4, 0, q)
        p = p*p/3
        a2 = a*a
        a4 = a2*a2
        b2 = b*b
        b4 = b2*b2
        c2 = c*c
        c4 = c2*c2
        e1 = p*(b4 + c4)
        e2 = p*(-a4 - b4)
        e3 = p*(a4 - c4)
        if self.imag(e1) == self.t(0):
            e1 = self.real(e1)
        if self.imag(e2) == self.t(0):
            e2 = self.real(e2)
        if self.imag(e3) == self.t(0):
            e3 = self.real(e3)
        return e1, e2, e3

# 8.6.7 Elliptic lattice invariants

    def elliptic_invariants_from_tau(self, tau):
        '''Elliptic lattice invariants'''
        tau = self.t(tau)
        e1, e2, e3 = self.elliptic_roots(tau)
        g2 = 2*(e1*e1 + e2*e2 + e3*e3)
        g3 = 4*e1*e2*e3
        if self.imag(g2) == self.t(0):
            g2 = self.real(g2)
        if self.imag(g3) == self.t(0):
            g3 = self.real(g3)
        return g2, g3





# %%%  8.7 Weierstrass elliptic functions

# 8.7.1 Weierstrass function ℘(𝑧, 𝜏 )

    def weierstrass_p_t(self, z, tau):
        '''Weierstrass function ℘(𝑧, 𝜏 )'''
        z = self.t(z)
        tau = self.t(tau)
        p = self.pi
        z = z * p
        q = self.exp(1j * p * tau)
        t20 = self.jtheta(2, 0, q)
        t30 = self.jtheta(3, 0, q)
        t4z = self.jtheta(4, z, q)
        t1z = self.jtheta(1, z, q)
        res1 = p*p*t20*t20*t30*t30*t4z*t4z/(t1z*t1z)
        res2 = -p*p*(t20**4+t30**4)/3
        res = res1+res2
        #res = mp.re(res)
        return res

# 8.7.2 Weierstrass function, first derivative: ℘′(𝑧, 𝜏 )

    def weierstrass_pprime_t(self, z, tau):
        '''Weierstrass function, first derivative: ℘′(𝑧, 𝜏 )'''
        z = self.t(z)
        tau = self.t(tau)
        p = self.pi
        zp = z * p
        q = self.exp(1j * p * tau)
        t20 = self.jtheta(2, 0, q)
        t30 = self.jtheta(3, 0, q)
        res1 = p*p*t20*t20*t30*t30
        f = self.jtheta(4, zp, q)
        g = self.jtheta(1, zp, q)
        f1 = self.jtheta(4, zp, q, derivative=1)
        g1 = self.jtheta(1, zp, q, derivative=1)
        res2 = p*(2*f*(g*f1-f*g1))/(g*g*g)
        res = res1*res2
        #res = mp.re(res)
        return res



# 8.7.3 Inverse Weierstrass function ℘−1 (𝑧, 𝜏 )

    def weierstrass_pinv_t(self, z, tau):
        '''Inverse Weierstrass function ℘−1 (𝑧, 𝜏 )'''
        z = self.t(z)
        tau = self.t(tau)
        e1, e2, e3 = self.elliptic_roots_from_tau(tau)
        res = self.elliptic_rf(z-e1, z-e2, z-e3)
        if self.imag(res) == self.t(0):
            res = self.real(res)
        return res


# 8.7.4 Weierstrass Zeta

    def weierstrass_zeta_t(self, z, tau):
        '''Weierstrass Zeta'''
        z = self.t(z)
        tau = self.t(tau)
        p = self.pi
        z = z * p
        q = self.exp(1j * p * tau)
        t10p1 = self.jtheta(1, 0, q, derivative=1)
        t10p3 = self.jtheta(1, 0, q, derivative=3)
        eta1 = -t10p3/t10p1 / 6
        t1zp1 = self.jtheta(1, z, q, derivative=1)
        t1z = self.jtheta(1, z, q)
        res = 2*eta1*z + t1zp1/t1z
        if self.imag(res) == self.t(0):
            res = self.real(res)
        return p*res


# 8.7.5 Weierstrass Sigma

    def weierstrass_sigma_t(self, z, tau):
        '''Weierstrass Sigma'''
        z = self.t(z)
        tau = self.t(tau)
        p = self.pi
        z = z * p
        q = self.exp(1j * p * tau)
        t10p1 = self.jtheta(1, 0, q, derivative=1)
        t10p3 = self.jtheta(1, 0, q, derivative=3)
        eta1 = -t10p3/t10p1 / 6
        t1z = self.jtheta(1, z, q)
        res = self.exp(eta1*z*z) * t1z/t10p1
        if self.imag(res) == self.t(0):
            res = self.real(res)
        return res/p




# %%%  8.8 Modular forms


# 8.8.1 Dedekind eta function

    def dedekind_eta(self, tau):
        '''Dedekind eta function'''
        tau = self.t(tau)
        if self.imag(tau) <= 0:
            raise Exception("imaginary part needs to be > 0")
        q = mp.qfrom(tau=tau)
        res = mp.jtheta(2, self.pi/6, pow(q*q, self.t(1)/6)) / mp.sqrt(3)
        if self.imag(res) == self.t(0):
            res = self.real(res)
        return res

# 8.8.2 Elliptic modular Lambda

    def modular_lambda(self, tau):
        '''Elliptic modular Lambda'''
        tau = self.t(tau)
        if self.imag(tau) <= 0:
            raise Exception("imaginary part needs to be > 0")
        q = mp.qfrom(tau=tau)
        t2 = self.jtheta(2, 0, q)
        t3 = self.jtheta(3, 0, q)
        res = (t2**4)/(t3**4)
        if self.imag(res) == self.t(0):
            res = self.real(res)
        return res

# 8.8.3 Elliptic modular Delta

    def modular_delta(self, tau):
        '''Elliptic modular Delta'''
        tau = self.t(tau)
        if self.imag(tau) <= 0:
            raise Exception("imaginary part needs to be > 0")
        res = (self.dedekind_eta(tau))**24
        if self.imag(res) == self.t(0):
            res = self.real(res)
        return res

# 8.8.4 Klein j-invariant

    def klein_j(self, tau):
        '''Klein j-invariant'''
        tau = self.t(tau)
        if self.imag(tau) <= 0:
            raise Exception("imaginary part needs to be > 0")
        res = mp.kleinj(tau) * 1728
        if self.imag(res) == self.t(0):
            res = self.real(res)
        return res









# %% 09 Lerch’s transcendent and related functions

# %%%  9.1 Overview LERCH’S TRANSCENDENT, POLYGAMMA

# 9.1.1 Lerch’s transcendent

    def lerch_phi(self, z, s, a):
        '''Lerch’s transcendent'''
        z = self.t(z)
        s = self.t(s)
        a = self.t(a)
        return mp.lerchphi(z, s, a)

# 9.1.2 Lerch’s zeta

    def lerch_zeta(self, lambda1, alpha, s):
        '''Lerch’s zeta'''
        lambda1 = self.t(lambda1)
        alpha = self.t(alpha)
        s = self.t(s)
        return mp.lerchphi(mp.exp(2*mp.pi()*1j*lambda1), s, alpha)


# %%%  9.2 Polygamma functions

# 9.2.1 Polygamma function 𝜓𝑚(𝑥)

    def polygamma(self, m, z):
        '''Polygamma function 𝜓𝑚(𝑥)'''
        m = self.t(m)
        z = self.t(z)
        return mp.psi(m, z)

# 9.2.2 TriGamma function 𝜓′(𝑥)

    def trigamma(self, z):
        '''TriGamma function 𝜓′(𝑥)'''
        z = self.t(z)
        return mp.psi(1, z)

# 9.2.3 DiGamma function 𝜓(𝑥)

    def digamma(self, z):
        '''DiGamma function 𝜓(𝑥)'''
        z = self.t(z)
        return mp.psi(0, z)

# 9.2.4 Harmonic numbers

    def harmonic(self, z):
        '''Harmonic numbers'''
        z = self.t(z)
        return mp.harmonic(z)


# %%%  9.3 Polylogarithms and related functions

# 9.3.1 Polylogarithm, Li𝑠(𝑧)

    def polylog(self, s, z):
        '''Polylogarithm, Li𝑠(𝑧)'''
        s = self.t(s)
        z = self.t(z)
        return mp.polylog(s, z)

# 9.3.2 Trilogarithm Function, Li3(𝑧)

    def trilog(self, z):
        '''Trilogarithm Function, Li3(𝑧)'''
        z = self.t(z)
        return mp.polylog(3, z)

# 9.3.3 Dilogarithm Function, Li2(𝑧)

    def dilog(self, z):
        '''Dilogarithm Function, Li2(𝑧)'''
        z = self.t(z)
        return mp.polylog(2, z)

# 9.3.4 Generalized Clausen sine function
    def clausen_sin(self, s, z):
        '''Generalized Clausen sine function'''
        s = self.t(s)
        z = self.t(z)
        return mp.clsin(s, z)

# 9.3.5 Generalized Clausen cosine function

    def clausen_cos(self, s, z):
        '''Generalized Clausen cosine function'''
        s = self.t(s)
        z = self.t(z)
        return mp.clcos(s, z)

# 9.3.6 Classical Clausen function

    def clausen2(self, z):
        '''Classical Clausen function'''
        z = self.t(z)
        return self.clausen_sin(2, z)

# 9.3.7 Bose-Einstein integrals of real order

    def bose_einstein(self, s, z, real4real=True):
        '''Bose-Einstein integrals of real order'''
        s = self.t(s)
        z = self.t(z)
        res = self.polylog(s+1, self.exp(z))
        if mp.im(z) == mp.mpf(0) and real4real:
            res = mp.re(res)
        return res

# 9.3.8 Fermi-Dirac integrals

    def fermi_dirac(self, s, z, real4real=True):
        '''Fermi-Dirac integrals'''
        s = self.t(s)
        z = self.t(z)
        res = -self.polylog(s+1, -self.exp(z))
        if mp.im(z) == mp.mpf(0) and real4real:
            res = mp.re(res)
        return res

# 9.3.9 Legendre’s chi function

    def legendre_chi(self, s, z, real4real=True):
        '''Legendre’s chi function'''
        s = self.t(s)
        z = self.t(z)
        res = 0.5 * (self.polylog(s, z) - self.polylog(s, -z))
        if mp.im(z) == mp.mpf(0) and real4real:
            res = mp.re(res)
        return res

# 9.3.10 Inverse tangent integral

    def inverse_tan_integral(self, s, z):
        '''Inverse tangent integral'''
        s = self.t(s)
        z = self.t(z)
        res = (self.polylog(s, 1j*z) - self.polylog(s, -1j*z))
        res = res / (2j)
        if mp.im(z) == mp.mpf(0):
            res = mp.re(res)
        return res



# %%%  9.4 Hurwitz zeta function and related functions

# 9.4.1 Hurwitz zeta function

    def hurwitz_zeta(self, s, a, derivative=0):
        '''Hurwitz zeta function'''
        s = self.t(s)
        a = self.t(a)
        return mp.zeta(s, a, derivative)

# 9.4.2 Generalized harmonic number function

    def harmonic2(self, z, r):
        '''Generalized harmonic number function'''
        z = self.t(z)
        r = self.t(r)
        if r == mp.mpf(1):
            return self.harmonic(z)
        else:
            return mp.zeta(r) - mp.zeta(r, z + 1)

# 9.4.3 Bernoulli numbers

    def bernoulli(self, n):
        '''Bernoulli numbers'''
        n = int(n)
        return mp.bernoulli(n)

# 9.4.4 Bernoulli polynomials

    def bernpoly(self, n, z):
        '''Bernoulli polynomials'''
        n = int(n)
        z = self.t(z)
        return mp.bernpoly(n, z)

# 9.4.5 Euler numbers

    def eulernum(self, n):
        '''Euler numbers'''
        n = int(n)
        return mp.eulernum(n)

# 9.4.6 Euler polynomials

    def eulerpoly(self, n, z):
        '''Euler polynomials'''
        n = int(n)
        z = self.t(z)
        return mp.eulerpoly(n, z)

# 9.4.7 Barnes G-function

    def barnes_g(self, z):
        '''Barnes G-function'''
        z = self.t(z)
        return mp.barnesg(z)

# 9.4.8 Logarithm of Barnes G function

    def logbarnes_g(self, z):
        '''Logarithm of Barnes G function'''
        z = self.t(z)
        return mp.ln(mp.barnesg(z))

# 9.4.9 Hyperfactorial

    def hyperfactorial(self, z):
        '''Hyperfactorial'''
        z = self.t(z)
        return mp.hyperfac(z)

# 9.4.10 Superfactorial

    def superfactorial(self, z):
        '''Superfactorial'''
        z = self.t(z)
        return mp.superfac(z)




# %%%  9.5 Riemann zeta function and related functions

# 9.5.1 Riemann zeta function

    def zeta(self, s):
        '''Riemann zeta function'''
        s = self.t(s)
        return mp.zeta(s, 1)

# 9.5.2 Riemann 𝜁(𝑠) − 1

    def zetam1(self, s):
        '''Riemann 𝜁(𝑠) − 1'''
        s = self.t(s)
        return mp.zeta(s, 2)

# 9.5.3 Riemann-Siegel theta function

    def hardy_theta(self, t):
        '''Riemann-Siegel theta function'''
        t = self.t(t)
        return mp.siegeltheta(t)

# 9.5.4 Riemann-Siegel Z function

    def hardy_z(self, t):
        '''Riemann-Siegel Z function'''
        t = self.t(t)
        return mp.siegelz(t)

# 9.5.5 Riemann (Landau) function 𝜉(𝑠)

    def riemann_xi(self, s):
        '''Riemann (Landau) function 𝜉(𝑠)'''
        s = self.t(s)
        res = 0.5*s*(s-1)*self.pi**(-s/2)*self.gamma(s/2)
        res = res * self.zeta(s)
        return res

# 9.5.6 Dirichlet eta function

    def dirichlet_eta(self, s):
        '''Dirichlet eta function'''
        s = self.t(s)
        return mp.altzeta(s)

# 9.5.7 Dirichlet 𝜂(𝑠) − 1: etam1(s)

    def dirichlet_etam1(self, s):
        '''Dirichlet 𝜂(𝑠) − 1: etam1(s)'''
        s = self.t(s)
        return self.dirichlet_eta(s) - 1

# 9.5.8 Dirichlet Beta function

    def dirichlet_beta(self, s):
        '''Dirichlet Beta function'''
        s = self.t(s)
        return mp.power(4, -s) * (mp.zeta(s, 0.25) - mp.zeta(s, 0.75))

# 9.5.9 Dirichlet Lambda function

    def dirichlet_lambda(self, s):
        '''Dirichlet Lambda function'''
        s = self.t(s)
        # return (1 - mp.power(2, -s)) * mp.zeta(s)
        return -self.exp2m1(-s) * self.zeta(s)

# 9.5.10 The nth nontrivial zero of Riemann's zeta on the critical line

    def zeta_zero(self, n):
        '''The nth nontrivial zero of Riemann's zeta on the critical line'''
        n = int(n)
        return mp.zetazero(n)





# %% 10 Hypergeometric Function 0_F_1 and related functions

# %%%  10.1 Overview

# 10.1.1 Confluent Hypergeometric Limit Function 0𝐹1

    def hyperg_0f1(self, b, x):
        '''Confluent Hypergeometric Limit Function 0F1'''
        b = self.t(b)
        x = self.t(x)
        return mp.hyp0f1(b, x)


# 10.1.2 Regularized Confluent Hypergeometric Limit Function 0𝐹1

    def hyperg_0f1r(self, b, x):
        '''Regularized Confluent Hypergeometric Limit Function 0F1r'''
        b = self.t(b)
        x = self.t(x)
        if self.isinteger(b) and (b <= 0):
            res = self.pow(x, -b + 1) * self.hyperg_0f1(-b + 2, x) / self.gamma(-b + 2)
        else:
            res = self.hyperg_0f1(b, x) / self.gamma(b)
        return res


### !!! Missing in documentation, move to chi-squared !!!
##    def chi_squared_nc_0f1_nc_pdf(self, x, nu, lambda1):
##        x = self.t(x)
##        nu = self.t(nu)
##        res = self.exp(-lambda1/2) * self.chi2_pdf(x, nu)
##        res = res * self.hyp0f1(nu/2, x * lambda1 / 4)
##        return res


# %%%  10.2 Bessel functions and modified Bessel functions of real or
    # complex order


# 10.2.1 Bessel function of the 1st kind 𝐽𝜈(𝑥)

    def bessel_jv(self, nu, x, scaled = False):
        '''Bessel function of the 1st kind 𝐽𝜈(𝑥)'''
        nu = self.t(nu)
        x = self.t(x)
        return mp.besselj(nu, x)

# 10.2.2 Bessel function of the 2nd kind 𝑌𝜈(𝑥)

    def bessel_yv(self, nu, x, scaled = False):
        '''Bessel function of the 2nd kind 𝑌𝜈(𝑥)'''
        nu = self.t(nu)
        x = self.t(x)
        return mp.bessely(nu, x)


# 10.2.3 First derivative of the Bessel function of the first kind: 𝐽′𝜈(𝑥)

    def bessel_jv_prime(self, nu, x, scaled = False):
        '''First derivative of the Bessel function of the 1st kind 𝐽𝜈(𝑥)'''
        nu = self.t(nu)
        x = self.t(x)
        return mp.besselj(nu, x, derivative=1)



# 10.2.4 First derivative of the Bessel function of the second kind 𝑌′𝜈 (𝑥)

    def bessel_yv_prime(self, nu, x, scaled = False):
        '''First derivative of the Bessel function of the 2nd kind 𝐽𝜈(𝑥)'''
        nu = self.t(nu)
        x = self.t(x)
        return mp.bessely(nu, x, derivative=1)



# 10.2.5 Zeros 𝑥𝑖 of the Bessel function of the first kind, 𝐽𝜈(𝑥𝑖) = 0

    def bessel_jv_zero(self, nu, m):
        '''Zeros 𝑥𝑖 of the Bessel function of the first kind, 𝐽𝜈(𝑥𝑖) = 0'''
        nu = self.t(nu)
        m = int(m)
        return mp.besseljzero(nu, m)

# 10.2.6 Zeros 𝑥𝑖 of the Bessel function of the second kind, 𝑌𝜈(𝑥𝑖) = 0

    def bessel_yv_zero(self, nu, m):
        '''Zeros 𝑥𝑖 of the Bessel function of the second kind, 𝑌𝜈(𝑥𝑖) = 0'''
        nu = self.t(nu)
        m = int(m)
        return mp.besselyzero(nu, m)




# %%%  10.3 Modified Bessel functions


# 10.3.1 Modified Bessel function of the 1st kind 𝐼𝜈(𝑥)

    def bessel_iv(self, n, z, scaled = False):
        '''Modified Bessel function of the 1st kind 𝐼𝜈(𝑥)'''
        n = self.t(n)
        z = self.t(z)
        return mp.besseli(n, z)


# 10.3.2 Modified Bessel function of the 2nd kind 𝐾𝜈(𝑥)

    def bessel_kv(self, n, z, scaled = False):
        '''Modified Bessel function of the 2nd kind 𝐾𝜈(𝑥)'''
        n = self.t(n)
        z = self.t(z)
        return mp.besselk(n, z)


# 10.3.3 First derivative of the Modified Bessel function of the 1st kind 𝐼'𝜈(𝑥)

    def bessel_iv_prime(self, nu, x, scaled = False):
        '''First derivative of the Modified Bessel function of the 1st kind 𝐼'𝜈(𝑥)'''
        nu = self.t(nu)
        x = self.t(x)
        return mp.besseli(nu, x, derivative=1)



# 10.3.4 First derivative of the Modified Bessel function of the 2nd kind 𝐾'𝜈(𝑥)

    def bessel_kv_prime(self, nu, x, scaled = False):
        '''First derivative of the Modified Bessel function of the 2nd kind 𝐾'𝜈(𝑥)'''
        nu = self.t(nu)
        x = self.t(x)
        return -0.5 * (mp.besselk(nu-1, x) + mp.besselk(nu+1, x))




# 10.3.5 Marcum Q function

    def marcum_q(self, m, a, b):
        '''Marcum Q function'''
        m = self.t(m)
        a = self.t(a)
        b = self.t(b)
        return self.dist_chi2_nc(2 * m, a * a).sf(b * b)




### !!! Missing in documentation, move to t-distribution !!!
##    def student_t_c_x(self, t, n):
##        t = self.t(t)
##        n = self.t(n)
##        res = self.besselk(n/2, self.sqrt(n) * self.fabs(t))
##        res = self.power(res, n/2)
##        res = res / self.gamma(n/2) * self.power(2, n/2-1)
##        return res





# %%%  10.4 Spherical Bessel functions

    # See also: https://github.com/fredrik-johansson/mpmath/issues/319

# 10.4.1 Spherical Bessel function of the first kind, 𝑗𝑛(𝑥)

    def sph_bessel_jn(self, n, x, scaled = False):
        '''Spherical Bessel function of the first kind, 𝑗𝑛(𝑥)'''
        n = self.t(n)
        x = self.t(x)
        res = mp.sqrt(0.5*mp.pi) * (1/mp.sqrt(x)) * mp.besselj(n+0.5, x)
        if self.imag(res) == 0:
            res = res.real
        return res


# 10.4.2 Spherical Bessel function of the second kind, 𝑦𝑛(𝑥)

    def sph_bessel_yn(self, n, x, scaled = False):
        '''Spherical Bessel function of the second kind, 𝑦𝑛(𝑥)'''
        n = self.t(n)
        x = self.t(x)
        res = mp.sqrt(0.5*mp.pi) * (1/mp.sqrt(x)) * mp.bessely(n+0.5, x)
        if self.imag(res) == 0:
            res = res.real
        return res


# 10.4.3 First derivative of the spherical Bessel function of the first
    # kind, 𝑗′𝑛(𝑥)

    def sph_bessel_jn_prime(self, n, x, scaled = False):
        '''First derivative of the spherical Bessel function of the first kind, 𝑗′𝑛(𝑥)'''
        n = self.t(n)
        x = self.t(x)
        if (abs(2*n+1) > 0.1):
            res = (n * self.sph_bessel_jn(n-1, x)-(n+1) * self.sph_bessel_jn(n+1, x))
            res = res / (2*n + 1)
        else:
            res = self.sph_bessel_jn(n-1, x)
            res = res - ((n+1) / x) * self.sph_bessel_jn(n, x)
        if self.imag(res) == 0:
            res = res.real
        return res


# 10.4.4 First derivative of the spherical Bessel function of the second
    # kind, 𝑦′𝑛(𝑥)

    def sph_bessel_yn_prime(self, n, x, scaled = False):
        '''First derivative of the spherical Bessel function of the second kind, 𝑦′𝑛(𝑥)'''
        n = self.t(n)
        x = self.t(x)
        if (abs(2*n+1) > 0.1):
            res = (n * self.sph_bessel_yn(n-1, x)-(n+1) * self.sph_bessel_yn(n+1, x))
            res = res / (2*n + 1)
        else:
            res = self.sph_bessel_yn(n-1, x)
            res = res - ((n+1) / x) * self.sph_bessel_yn(n, x)
        if self.imag(res) == 0:
            res = res.real
        return res



# 10.4.5 Zeros 𝑥𝑖 of the spherical Bessel function of the first kind, 𝑗𝑛(𝑥𝑖) = 0

    def sph_bessel_jn_zero(self, n, m):
        '''Zeros 𝑥𝑖 of the spherical Bessel function of the first kind, 𝐽𝜈(𝑥𝑖) = 0'''
        n = int(n)
        m = int(m)
        return mp.besseljzero(n+0.5, m)

# 10.4.6 Zeros 𝑥𝑖 of the spherical Bessel function of the second kind, 𝑦𝑛(𝑥𝑖) = 0

    def sph_bessel_yn_zero(self, n, m):
        '''Zeros 𝑥𝑖 of the spherical Bessel function of the second kind, 𝑌𝜈(𝑥𝑖) = 0'''
        n = int(n)
        m = int(m)
        return mp.besselyzero(n+0.5, m)





# %%%  10.5 Modified Spherical Bessel functions


# 10.5.1 Modified Spherical Bessel function of the first kind, 𝑖𝑛(𝑥)

    def sph_bessel_in(self, n, x, scaled = False):
        '''Modified Spherical Bessel function of the first kind, 𝑖𝑛(𝑥)'''
        n = self.t(n)
        x = self.t(x)
        res = mp.sqrt(0.5*mp.pi) * (1/mp.sqrt(x)) * mp.besseli(n+0.5, x)
        if self.imag(res) == 0:
            res = res.real
        return res


# 10.5.2 Modified Spherical Bessel function of the second kind, 𝑘𝑛(𝑥)

    def sph_bessel_kn(self, n, x, scaled = False):
        '''Modified Spherical Bessel function of the second kind, 𝑘𝑛(𝑥)'''
        n = self.t(n)
        x = self.t(x)
        res = mp.sqrt(0.5*mp.pi) * (1/mp.sqrt(x)) * mp.besselk(n+0.5, x)
        if self.imag(res) == 0:
            res = res.real
        return res


# 10.5.3 First derivative of the Modified Spherical Bessel function of the first kind, 𝑖𝑛'(𝑥)

    def sph_bessel_in_prime(self, n, x, scaled = False):
        '''First derivative of the Modified Spherical Bessel function of the first kind, 𝑖𝑛'(𝑥'''
        n = self.t(n)
        x = self.t(x)
        if (abs(2*n+1) > 0.1):
            res = (n * self.sph_bessel_in(n-1, x) + (n+1) * self.sph_bessel_in(n+1, x))
            res = res / (2*n + 1)
        else:
            res = self.sph_bessel_in(n-1, x)
            res = res - ((n+1) / x) * self.sph_bessel_in(n, x)
        if self.imag(res) == 0:
            res = res.real
        return res


##    def sph_bessel_in_prime(self, n, x1, scaled = False):
##        '''First derivative of the Modified Spherical Bessel function of the first kind, 𝑖𝑛'(𝑥'''
##        res = mp.diff(lambda x: self.sph_bessel_in(n, x, False), x1)
##        return res



# 10.5.4 First derivative of the Modified Spherical Bessel function of the second kind, 𝑘𝑛'(𝑥)

    def sph_bessel_kn_prime(self, n, x, scaled = False):
        '''First derivative of the Modified Spherical Bessel function of the second kind, 𝑘𝑛'(𝑥)'''
        n = self.t(n)
        x = self.t(x)
        if (abs(2*n+1) > 0.1):
            res = -(n * self.sph_bessel_kn(n-1, x) + (n+1) * self.sph_bessel_kn(n+1, x))
            res = res / (2*n + 1)
        else:
            res = self.sph_bessel_kn(n-1, x)
            res = res - ((n+1) / x) * self.sph_bessel_kn(n, x)
        if self.imag(res) == 0:
            res = res.real
        return res


##    def sph_bessel_kn_prime(self, n, x1, scaled = False):
##        '''First derivative of the Modified Spherical Bessel function of the first kind, 𝑖𝑛'(𝑥'''
##        res = mp.diff(lambda x: self.sph_bessel_kn(n, x, False), x1)
##        return res




# 10.5.5  Bessel bessel polynomial besselpoly(n, x)

    def besselpoly(self, n, x):
        '''Bessel bessel polynomial besselpoly(n, x)'''

        def besselpoly_(n, x):
            res = self.exp2(n + 1) * self.pow(1 / x, n + 1) * self.hyperg_u(n + 1, 2 * n + 2, 2 / x)
            return res

        n = self.t(n)
        x = self.t(x)
        if self.iszero(x):
            h = self.t(self.sqrt(self.epsilon()));
            res1 = besselpoly_(n, h * (1 + self.onej));
            res2 = besselpoly_(n, -h * (1 + self.onej));
            if (self.sign(res1.real) == self.sign(res2.real)):
                res = (res1 + res2) / 2
            else: return self.nan;
        res = besselpoly_(n, x)
        if self.imag(res) == 0:
            res = res.real
        return res



# 10.5.6  Reverse Bessel bessel polynomial besseltheta(n, x)

    def besseltheta(self, n, x):
        '''Reverse Bessel bessel polynomial besseltheta(n, x)'''

        def besseltheta_(n, x):
            res = self.exp2(n + 1) * self.pow(x, 2 * n + 1) * self.hyperg_u(n + 1, 2 * n + 2, 2 * x)
            return res

        n = self.t(n)
        x = self.t(x)
        if self.iszero(x):
            h = self.t(self.sqrt(self.epsilon()));
            res1 = besseltheta_(n, h * (1 + self.onej));
            res2 = besseltheta_(n, -h * (1 + self.onej));
            if (self.sign(res1.real) == self.sign(res2.real)):
                res = (res1 + res2) / 2
            else: return self.nan;
        res = besseltheta_(n, x)
        if self.imag(res) == 0:
            res = res.real
        return res




# %%%  10.6 Hankel functions


# 10.6.1 Hankel function of the first kind 𝐻1,𝜈(𝑥)

    def hankel_h1(self, n, z, scaled = False):
        '''Hankel function of the first kind 𝐻1,𝜈(𝑥)'''
        n = self.t(n)
        z = self.t(z)
        return mp.hankel1(n, z, scaled = False)

# 10.6.2 Hankel function of the second kind 𝐻2,𝜈(𝑥)

    def hankel_h2(self, n, z, scaled = False):
        '''Hankel function of the second kind 𝐻2,𝜈(𝑥)'''
        n = self.t(n)
        z = self.t(z)
        return mp.hankel2(n, z)


# 10.6.3 Spherical Hankel function of the first kind, ℎ1,𝑛(𝑥)

    def sph_hankel_h1(self, n, z, scaled = False):
        '''Spherical Hankel function of the first kind, ℎ1,𝑛(𝑥)'''
        n = self.t(n)
        z = self.t(z)
        res = self.sph_bessel_jn(n, z) + self.j * self.sph_bessel_yn(n, z)
        return res


# 10.6.4 Spherical Hankel function of the second kind, ℎ2,𝑛(𝑥)
    def sph_hankel_h2(self, n, z, scaled = False):
        '''Spherical Hankel function of the first kind, ℎ1,𝑛(𝑥)'''
        n = self.t(n)
        z = self.t(z)
        res = self.sph_bessel_jn(n, z) - self.j * self.sph_bessel_yn(n, z)
        return res





# %%%  10.7 Airy functions, TODO: scaled functions

# 10.7.1 Airy function Ai

    def airy_ai(self, z, scaled = False):
        '''Airy function Ai'''
        z = self.t(z)
        return mp.airyai(z)


# 10.7.2 Airy function Bi

    def airy_bi(self, z, scaled = False):
        '''Airy function Bi'''
        z = self.t(z)
        return mp.airybi(z)


# 10.7.5 Airy Ai'(x)

    def airy_ai_prime(self, z, scaled = False):
        '''Airy Ai'(x)'''
        z = self.t(z)
        return mp.airyai(z, 1)

# 10.7.6 Airy Bi'(x)

    def airy_bi_prime(self, z, scaled = False):
        '''Airy Bi'(x)'''
        z = self.t(z)
        return mp.airybi(z, 1)


# 10.7.3 Zeros 𝑥𝑖 of the Airy function Ai, Ai(𝑥𝑖) = 0

    def airy_ai_zero(self, k):
        '''Zeros 𝑥𝑖 of the Airy function Ai, Ai(𝑥𝑖) = 0'''
        k = int(k)
        return mp.airyaizero(k)


# 10.7.4 Zeros 𝑥𝑖 of the Airy function Bi, Bi(𝑥𝑖) = 0

    def airy_bi_zero(self, k):
        '''Zeros 𝑥𝑖 of the Airy function Bi, Bi(𝑥𝑖) = 0'''
        k = int(k)
        return mp.airybizero(k)






# %%%  10.5 Kelvin functions, TODO: scaled functions


# 10.5.1 Kelvin function ber

    def kelvin_ber(self, nu, x, scaled):
        '''Kelvin function ber'''
        nu = self.t(nu)
        x = self.t(x)
        a = 0.5 * mp.sqrt(mp.mpf(2))
        j1 = mp.besselj(nu, x * (-a + 1j*a))
        j2 = mp.besselj(nu, x * (-a - 1j*a))
        res = 0.5 * (j1 + j2)
        if mp.im(res) == mp.mpf(0):
            res = mp.re(res)
        return res


# 10.5.2 Kelvin function bei

    def kelvin_bei(self, nu, x, scaled):
        '''Kelvin function bei'''
        nu = self.t(nu)
        x = self.t(x)
        a = 0.5 * mp.sqrt(mp.mpf(2))
        j1 = mp.besselj(nu, x * (-a + 1j*a))
        j2 = mp.besselj(nu, x * (-a - 1j*a))
        res = -0.5j * (j1 - j2)
        if mp.im(res) == mp.mpf(0):
            res = mp.re(res)
        return res


# 10.5.3 Kelvin function ker

    def kelvin_ker(self, nu, x, scaled):
        '''Kelvin function ker'''
        nu = self.t(nu)
        x = self.t(x)
        a = 0.5 * mp.sqrt(mp.mpf(2))
        k1 = mp.exp(-1j*nu*mp.pi()/2) * mp.besselk(nu, x * (a + 1j*a))
        k2 = mp.exp(1j*nu*mp.pi()/2) * mp.besselk(nu, x * (a - 1j*a))
        res = 0.5 * (k1 + k2)
        if mp.im(res) == mp.mpf(0):
            res = mp.re(res)
        return res


# 10.5.4 Kelvin function kei

    def kelvin_kei(self, nu, x, scaled):
        '''Kelvin function kei'''
        nu = self.t(nu)
        x = self.t(x)
        a = 0.5 * mp.sqrt(mp.mpf(2))
        k1 = mp.exp(-1j*nu*mp.pi()/2) * mp.besselk(nu, x * (a + 1j*a))
        k2 = mp.exp(1j*nu*mp.pi()/2) * mp.besselk(nu, x * (a - 1j*a))
        res = -0.5j * (k1 - k2)
        if mp.im(res) == mp.mpf(0):
            res = mp.re(res)
        return res




# 10.5.5 First derivative of Kelvin function ber

    def kelvin_ber_prime(self, nu, x, scaled):
        '''First derivative of Kelvin function ber'''
        nu = self.t(nu)
        x = self.t(x)
        a = 0.5 * self.sqrt(self.t(2))
        ia = self.onej * a
        a1 = -a + ia
        a2 = -a - ia
        res = 0.5 * (a1 * self.bessel_jv_prime(nu, x * a1)
            + a2 * self.bessel_jv_prime(nu, x * a2));
        if self.imag(res) == self.t(0):
            res = res.real
        return res


# 10.5.6 First derivative of Kelvin function bei

    def kelvin_bei_prime(self, nu, x, scaled):
        '''First derivative of Kelvin function bei'''
        nu = self.t(nu)
        x = self.t(x)
        a = 0.5 * self.sqrt(self.t(2))
        i = self.onej
        ia = i * a
        a1 = -a + ia
        a2 = -a - ia
        res = 0.5 * (a1 * self.bessel_jv_prime(nu, x * a1)
            - a2 * self.bessel_jv_prime(nu, x * a2)) / i
        if self.imag(res) == self.t(0):
            res = res.real
        return res


# 10.5.7 First derivative of Kelvin function ker

    def kelvin_ker_prime(self, nu, x, scaled):
        '''First derivative of Kelvin function ker'''
        nu = self.t(nu)
        x = self.t(x)
        a = 0.5 * self.sqrt(self.t(2))
        i = self.onej
        ia = i * a
        p = 0.5 * i * nu * self.pi;
        e1 = self.exp(-p);
        e2 = self.exp(p);
        a1 = a + ia
        a2 = a - ia
        res = 0.5 * (e1 * a1 * self.bessel_kv_prime(nu, x * a1)
            + e2 * a2 * self.bessel_kv_prime(nu, x * a2))
        if self.imag(res) == self.t(0):
            res = res.real
        return res


# 10.5.8 First derivative of Kelvin function kei

    def kelvin_kei_prime(self, nu, x, scaled):
        '''First derivative of Kelvin function kei'''
        nu = self.t(nu)
        x = self.t(x)
        a = 0.5 * self.sqrt(self.t(2))
        i = self.onej
        ia = i * a
        p = 0.5 * i * nu * self.pi;
        e1 = self.exp(-p);
        e2 = self.exp(p);
        a1 = a + ia
        a2 = a - ia
        res = 0.5 * (e1 * a1 * self.bessel_kv_prime(nu, x * a1)
            - e2 * a2 * self.bessel_kv_prime(nu, x * a2)) / i
        if self.imag(res) == self.t(0):
            res = res.real
        return res









# %% 11 Hypergeometric Function 1_F_1 and related functions

# %%%  11.1 Overview

# 11.1.1 Kummer’s Confluent Hypergeometric Function 1𝐹1

    def hyperg_1f1(self, a, b, x):
        '''Kummer’s Confluent Hypergeometric Function 1𝐹1'''
        a = self.t(a)
        b = self.t(b)
        x = self.t(x)
        return mp.hyp1f1(a, b, x)

# 11.1.2 Regularized Kummer’s Confluent Hypergeometric Function 1𝐹1

    def hyperg_1f1r(self, a, b, x):
        '''Regularized Kummer’s Confluent Hypergeometric Function 1𝐹1'''
        a = self.t(a)
        b = self.t(b)
        x = self.t(x)
        if self.isinteger(b) and (b <= 0):
            n = int(-b)
            res = self.rising_factorial(a, n + 1) * self.pow(x, n + 1) / self.gamma(n + 2)
            res *= self.hyperg_1f1(a + n + 1, n + 2, x)
        else:
            res = self.hyperg_1f1(a, b, x) / self.gamma(b)
        return res


# 11.1.3 Tricomi’s Confluent Hypergeometric Function 𝑈

    def hyperg_u(self, a, b, z):
        '''Tricomi’s Confluent Hypergeometric Function 𝑈'''
        a = self.t(a)
        b = self.t(b)
        z = self.t(z)
        return mp.hyperu(a, b, z)


# 11.1.4 Generalized Laguerre polynomials, 𝐿𝑚𝑛(𝑥)

    def laguerre_l(self, n, a, z):
        '''Generalized Laguerre polynomials, 𝐿𝑚𝑛(𝑥)'''
        n = self.t(n)
        a = self.t(a)
        z = self.t(z)
        return mp.laguerre(n, a, z)


# 11.1.1 Hermite polynomials (physicist)

    def hermite_h(self, n, z):
        '''Hermite polynomials (physicist)'''
        n = self.t(n)
        z = self.t(z)
        return mp.hermite(n, z)


# 11.1.5 Hermite polynomials (probabilist)

    def hermite_he(self, n, z):
        '''Hermite polynomials (probabilist)'''
        n = self.t(n)
        z = self.t(z)
        res = 2**(-n/2) * self.hermite_h(n, z/self.sqrt(2))
        return res




# %%%  11.2 Incomplete gamma functions

# 11.2.1 Lower normalised incomplete gamma function

    def gamma_p(self, a, z):
        '''Lower normalised incomplete gamma function'''
        a = self.t(a)
        z = self.t(z)
        return mp.gammainc(a, 0, z, True)

# 11.2.2 Upper normalised incomplete gamma function

    def gamma_q(self, a, z):
        '''Upper normalised incomplete gamma function'''
        a = self.t(a)
        z = self.t(z)
        return mp.gammainc(a, z, mp.inf, True)

# 11.2.3 Lower non-normalised incomplete gamma function, 𝛾(𝑎, 𝑥)

    def gamma_lower(self, a, z):
        '''Lower non-normalised incomplete gamma function, 𝛾(𝑎, 𝑥)'''
        a = self.t(a)
        z = self.t(z)
        return mp.gammainc(a, 0, z, False)

# 11.2.4 Upper non-normalised incomplete gamma function, Γ(𝑎, 𝑥)

    def gamma_upper(self, a, z):
        '''Upper non-normalised incomplete gamma function, Γ(𝑎, 𝑥)'''
        a = self.t(a)
        z = self.t(z)
        return mp.gammainc(a, z, mp.inf, False)


# 11.2.5 Derivative of the incomplete gamma function

    def gamma_p_prime(self, a, z):
        '''Derivative of the incomplete gamma function'''
        a = self.t(a)
        z = self.t(z)
        return mp.exp(-z) * mp.power(z, a-1) / mp.gamma(a)


# 11.2.6 Inverse of the real lower normalised incomplete gamma function

    def gamma_p_inv(self, a, p):
        '''Returns the Inverse of the real lower normalised incomplete gamma
        function.'''
        a = self.t(a)
        p = self.t(p)
        return ctxm.real_gamma_p_inv(self, a, p)


# 11.2.7 Inverse of the real upper normalised incomplete gamma function

    def gamma_q_inv(self, a, q):
        '''Returns the Inverse of the real upper normalised incomplete gamma
        function.'''
        a = self.t(a)
        q = self.t(q)
        return ctxm.real_gamma_q_inv(self, a, q)


# %%%  11.3 Coulomb, Whittaker and parabolic cylinder function

# 11.3.0 Normalizing Gamow constant for Coulomb wave functions

    def coulombc(self, l, eta):
        '''Normalizing Gamow constant for Coulomb wave functions'''
        l = self.t(l)
        eta = self.t(eta)
        return mp.coulombc(l, eta)


# 11.3.1 Coulomb wave function F

    def coulomb_f(self, l, eta, z):
        '''Coulomb wave function F'''
        l = self.t(l)
        eta = self.t(eta)
        z = self.t(z)
        return mp.coulombf(l, eta, z)


# 11.3.2 Coulomb wave function G

    def coulomb_g(self, l, eta, z):
        '''Coulomb wave function G'''
        l = self.t(l)
        eta = self.t(eta)
        z = self.t(z)
        return mp.coulombg(l, eta, z)


# 11.3.3 Coulomb wave function Hplus

    def coulomb_hplus(self, l, eta, z):
        '''Coulomb wave function Hplus'''
        l = self.t(l)
        eta = self.t(eta)
        z = self.t(z)
        return mp.coulombg(l, eta, z) + 1j * mp.coulombf(l, eta, z)


# 11.3.4 Coulomb wave function Hminus

    def coulomb_hminus(self, l, eta, z):
        '''Coulomb wave function Hminus'''
        l = self.t(l)
        eta = self.t(eta)
        z = self.t(z)
        return mp.coulombg(l, eta, z) - 1j*mp.coulombf(l, eta, z)


# 11.3.5 Whittaker function M

    def whittaker_m(self, k, m, z):
        '''Whittaker function M'''
        k = self.t(k)
        m = self.t(m)
        z = self.t(z)
        return mp.whitm(k, m, z)


# 11.3.6 Whittaker function W

    def whittaker_w(self, k, m, z):
        '''Whittaker function W'''
        k = self.t(k)
        m = self.t(m)
        z = self.t(z)
        return mp.whitw(k, m, z)


# 11.3.7 Parabolic cylinder function D

    def pcfd(self, n, z):
        '''Parabolic cylinder function D'''
        n = self.t(n)
        z = self.t(z)
        return mp.pcfd(n, z)


# 11.3.8 Parabolic cylinder function U

    def pcfu(self, a, z):
        '''Parabolic cylinder function U'''
        a = self.t(a)
        z = self.t(z)
        return mp.pcfu(a, z)


# 11.3.9 Parabolic cylinder function V

    def pcfv(self, a, z):
        '''Parabolic cylinder function V'''
        a = self.t(a)
        z = self.t(z)
        return mp.pcfv(a, z)


# 11.3.10 Parabolic cylinder function W

    def pcfw(self, a, z):
        '''Parabolic cylinder function W'''
        a = self.t(a)
        z = self.t(z)
        return mp.pcfw(a, z)









# %%%  11.4 Error function and related functions


# 11.4.1 Error function erf

    def erf(self, z):
        '''Error function erf'''
        z = self.t(z)
        return mp.erf(z)


# 11.4.2 Complementary error function erfc

    def erfc(self, z):
        '''Complementary error function erfc'''
        z = self.t(z)
        return mp.erfc(z)



# 11.4.3 Inverse of the real error function

    def erf_inv(self, prob):
        '''Returns the Inverse of the real error function.'''
        prob = self.t(prob)
        return mp.erfinv(prob)


# 11.4.4 Inverse of the real complementory error function

    def erfc_inv(self, prob):
        '''Returns the Inverse of the real complementory error function.'''
        prob = self.t(prob) - 1
        res = mp.erfinv(prob)
        res = -res
        return res


# 11.4.5 Standard normal density function

    def ndens(self, z):
        '''Returns the Standard normal density function.'''
        z = self.t(z)
        a = mp.exp(-0.5*z*z)/mp.sqrt(2*mp.pi)
        return a


# 11.4.6 Standard normal cumulative distribution function

    def ndis(self, x):
        '''Returns the Standard normal cumulative distribution function.'''
        x = self.t(x)
        a = 0.5 * mp.erfc(-x/mp.sqrt(2))
        return a


# 11.7.7 Standard normal percentage point function

    def ndisx(self, p):
        '''Returns the Standard normal percentage point function.'''
        p = self.t(p)
        return -self.sqrt(2) * self.erfc_inv(2*p)


# 11.3.8 Imaginary error function erfi

    def erfi(self, z):
        '''Imaginary error function erfi'''
        z = self.t(z)
        return mp.erfi(z)


# 11.4.9 Dawson’s integral

    def dawson(self, z):
        '''Dawson’s integral'''
        z = self.t(z)
        res = 0.5 * mp.sqrt(mp.pi()) * mp.exp(-z*z)
        res = res * mp.erfi(z)
        return res


# 11.4.10 Faddeeva function

    def faddeeva(self, z):
        '''Faddeeva function'''
        z = self.t(z)
        res = mp.exp(-z*z) * mp.erfc(-1j * z)
        return res


# 11.4.11 Fresnel sine integral

    def fresnel_s(self, z):
        '''Fresnel sine integral'''
        z = self.t(z)
        return mp.fresnels(z)


# 11.4.12 Fresnel cosine integral

    def fresnel_c(self, z):
        '''Fresnel cosine integral'''
        z = self.t(z)
        return mp.fresnelc(z)


# 11.4.13 Owen’s T function

    def owen_t(self, h, a):
        '''Returns Owen’s 𝑇 function via Verified Integration'''
        h = self.t(h)
        a = self.t(a)
        res = ctxm.owent_quad(self, h, a)
        return res



# %%%  11.5 Exponential integrals and related functions

# 11.5.1 Exponential integral E1

    def exp_integral_e1(self, z):
        '''Exponential integral E1'''
        z = self.t(z)
        return mp.e1(z)


# 11.5.2 Exponential integral Ei

    def exp_integral_ei(self, z):
        '''Exponential integral Ei'''
        z = self.t(z)
        return mp.ei(z)


# 11.5.3 Logarithmic integral li

    def log_integral(self, z, offset=False):
        '''Logarithmic integral li'''
        z = self.t(z)
        return mp.li(z, offset)


# 11.5.4 Hyperbolic sine integral shi

    def sinh_integral(self, z):
        '''Hyperbolic sine integral shi'''
        z = self.t(z)
        return mp.shi(z)


# 11.5.5 Hyperbolic cosine integral Chi

    def cosh_integral(self, z):
        '''Hyperbolic cosine integral Chi'''
        z = self.t(z)
        return mp.chi(z)


# 11.5.6 Exponential integral 𝐸𝑛

    def exp_integral_en(self, n, z):
        '''Exponential integral 𝐸𝑛'''
        n = self.t(n)
        z = self.t(z)
        return mp.expint(n, z)


# 11.5.7 Sine integral si
    def sin_integral(self, z):
        '''Sine integral si'''
        z = self.t(z)
        return mp.si(z)


# 11.5.8 Cosine integral Ci

    def cos_integral(self, z):
        '''Cosine integral Ci'''
        z = self.t(z)
        return mp.ci(z)








# %% 12 Hypergeometric Function 2F1 and 1F2 (and related functions)

# %%%  12.1 Overview

# 12.1.1 Gauss Hypergeometric Function 2𝐹1

    def hyperg_2f1(self, a, b, c, z):
        '''Gauss Hypergeometric Function 2𝐹1'''
        a = self.t(a)
        b = self.t(b)
        c = self.t(c)
        z = self.t(z)
        return mp.hyp2f1(a, b, c, z)



# 12.1.2 Regularized Gauss Hypergeometric Function 2𝐹1

    def hyperg_2f1r(self, a, b, c, z):
        '''Regularized Gauss Hypergeometric Function 2𝐹1'''
        a = self.t(a)
        b = self.t(b)
        c = self.t(c)
        z = self.t(z)
        return mp.hyp2f1(a, b, c, z) / mp.gamma(c)





# %%%  12.2 Chebyshev, Gegenbauer and Jacobi polynomials

# 12.2.1 Chebyshev polynomial of the first kind, 𝑇𝑛(𝑥)

    def chebyshev_t(self, n, z):
        '''Chebyshev polynomial of the first kind, 𝑇𝑛(𝑥)'''
        n = self.t(n)
        z = self.t(z)
        return mp.chebyt(n, z)


# 12.2.2 Chebyshev polynomial of the second kind, 𝑈𝑛(𝑥)

    def chebyshev_u(self, n, z):
        '''Chebyshev polynomial of the second kind, 𝑈𝑛(𝑥)'''
        n = self.t(n)
        z = self.t(z)
        return mp.chebyu(n, z)


# 12.2.3 Chebyshev polynomial of the third kind, n
    def chebyshev_v(self, n, z):
        '''Chebyshev polynomial of the third kind, 𝑈𝑛(𝑥)'''
        n = self.t(n)
        z = self.t(z)
        res = self.expjpi(n) * (2 * n + 1) * self.hyperg_2f1(-n, n + 1, self.t(1.5), (1 + z) / 2)
        if self.imag(res) == self.t(0):
            res = res.real
        return res


# 12.2.4 Chebyshev polynomial of the fourth kind, W
    def chebyshev_w(self, n, z):
        '''Chebyshev polynomial of the fourth kind, 𝑈𝑛(𝑥)'''
        n = self.t(n)
        z = self.t(z)
        res = self.expjpi(n) * self.hyperg_2f1(-n, n + 1, self.t(0.5), (1 + z) / 2)
        if self.imag(res) == self.t(0):
            res = res.real
        return res




# 12.2.5 Gegenbauer polynomials, 𝐶𝛼𝑛 (𝑥)

    def gegenbauer_c(self, n, a, z):
        '''Gegenbauer polynomials, 𝐶𝛼𝑛 (𝑥)'''
        n = self.t(n)
        a = self.t(a)
        z = self.t(z)
        return mp.gegenbauer(n, a, z)


# 12.2.6 Jacobi polynomials, 𝑃(𝛼,𝛽)𝑛

    def jacobi_p(self, n, a, b, z):
        '''Jacobi polynomials, 𝑃(𝛼,𝛽)𝑛'''
        n = self.t(n)
        a = self.t(a)
        b = self.t(b)
        z = self.t(z)
        return mp.jacobi(n, a, b, z)


# 12.2.7 Zernike radial polynomials

    def zernike_r(self, n, m, r):
        '''Jacobi polynomials, 𝑃(𝛼,𝛽)𝑛'''
        n = int(n)
        m = int(m)
        r = self.t(r)
        if (r>=0) and (n>=m) and (m>=0) and ((n-m)%2 == 0):
            return r**m * self.jacobi_p((n - m) / 2, 0, m, 2 * r * r - 1)
        else: return 0




# %%%  12.3 Legendre polynomials and related

# 12.3.1 Legendre polynomials / functions, 𝑃𝑙(𝑥)

    def legendre_p(self, n, z):
        '''Legendre polynomials / functions, 𝑃𝑙(𝑥)'''
        n = self.t(n)
        z = self.t(z)
        return self.legendre_plm(n, 0, z)


# 12.3.2 Associated Legendre polynomials / functions, 𝑃𝑚𝑙 (𝑥)

    def legendre_plm(self, l, m, z):
        '''Associated Legendre polynomials / functions, 𝑃𝑚𝑙 (𝑥)'''
        l = self.t(l)
        m = self.t(m)
        z = self.t(z)
        if abs(self.real(z)) < 1: res = mp.legenp(l, m, z, 2);
        else: res = mp.legenp(l, m, z, 3);
        return res


# 12.3.3 Associated Legendre function of the second kind, 𝑄𝑙(𝑥)

    def legendre_q(self, n, z):
        '''Legendre function of the second kind, 𝑄𝑙(𝑥)'''
        n = self.t(n)
        z = self.t(z)
        return self.legendre_qlm(n, 0, z)


# 12.3.4 Associated Legendre function of the second kind, 𝑄𝑙(𝑥)

    def legendre_qlm(self, l, m, z, type=2):
        '''Associated Legendre function of the second kind, 𝑄𝑙(𝑥)'''
        l = self.t(l)
        m = self.t(m)
        z = self.t(z)
        if abs(self.real(z)) < 1: res = mp.legenq(l, m, z, 2);
        else: res = mp.legenq(l, m, z, 3);
        return res


# 12.3.5 Spherical harmonics, 𝑌 𝑚𝑛 (𝜃, 𝜑)

    def spherical_y(self, l, m, theta, phi):
        '''Spherical harmonics, 𝑌 𝑚𝑛 (𝜃, 𝜑)'''
        l = int(l)
        m = int(m)
        theta = self.t(theta)
        phi = self.t(phi)
        return mp.spherharm(l, m, theta, phi)


# 12.3.6 Toroidal harmonics, P

    def toroidal_plm(self, l, m, x):
        '''Associated Legendre function of the second kind, 𝑄𝑙(𝑥)'''
        l = int(l)
        m = int(m)
        x = self.t(x)
        nu = l - self.t(0.5);
        if (x < 1): return self.nan
        if (x == 1): return self.hyperg_2f1r(nu + 1, -nu, 1 - m, (1 - x) / 2)
        res = mp.legenp(self.t(l - 0.5), self.t(m), self.t(x), type=3);
        if self.imag(res) == self.t(0):
            res = res.real
        return res



# 12.3.7 Toroidal harmonics, Q

    def toroidal_qlm(self, l, m, x):
        '''Associated Legendre function of the second kind, 𝑄𝑙(𝑥)'''
        l = self.t(l)
        m = self.t(m)
        x = self.t(x)
        if (x < 1): return self.nan
        res = mp.legenq(self.t(l - 0.5), self.t(m), self.t(x), type=3)
        if self.imag(res) == self.t(0):
            res = res.real
        return res




# %%%  12.4 Incomplete Beta

# 12.4.0 General incomplete beta function

    def betainc(self, a, b, z1=0, z2=1, regularized=False):
        '''General incomplete beta function'''
        a = self.t(a)
        b = self.t(b)
        z1 = self.t(z1)
        z2 = self.t(z2)
        return mp.betainc(a, b, z1, z2, regularized)


# 12.4.1 Non-Normalised incomplete beta function

    def beta_lower(self, a, b, z):
        '''Non-Normalised incomplete beta function'''
        a = self.t(a)
        b = self.t(b)
        z = self.t(z)
        return mp.betainc(a, b, 0, z, False)   # beta3


# 12.4.2 Normalised incomplete beta function

    def ibeta(self, a, b, z):
        '''Normalised incomplete beta function'''
        a = self.t(a)
        b = self.t(b)
        z = self.t(z)
        return mp.betainc(a, b, 0, z, True)


# 12.4.3 Derivative of the incomplete beta function

    def ibeta_prime(self, a, b, x):
        '''Derivative of the incomplete beta function'''
        a = self.t(a)
        b = self.t(b)
        x = self.t(x)
        return self.power(x, a-1) * self.power(1-x, b-1) / self.beta(a, b)


# 12.4.4 Real non-normalized upper incomplete beta function

    def beta_upper(self, a, b, z):
        '''beta_upper'''
        a = self.t(a)
        b = self.t(b)
        z = self.t(z)
        return self.beta(a, b) - self.beta_lower(a, b, z)


# 12.4.5 Real normalized complementory incomplete beta function

    def ibetac(self, a, b, x):
        '''Real normalized complementory incomplete beta function'''
        a = self.t(a)
        b = self.t(b)
        x = self.t(x)
        return ctxm.real_ibetac(self, a, b, x)


# 12.4.6 Inverse of the real normalised incomplete beta function

    def ibeta_inv(self, a, b, prob):
        '''Returns the Inverse of the real normalised incomplete beta
        function.'''
        a = self.t(a)
        b = self.t(b)
        prob = self.t(prob)
        return ctxm.real_ibeta_inv(self, a, b, prob)



# 12.4.7 Inverse of the real normalised complementary incomplete beta function

    def ibetac_inv(self, a, b, prob):
        '''Returns the Inverse of the real normalised complementary incomplete
        beta function.'''
        a = self.t(a)
        b = self.t(b)
        prob = self.t(prob)
        return ctxm.real_ibetac_inv(self, a, b, prob)






# %%%  12.5 Hypergeometric function 1𝐹2

# 12.5.1 Non-regularized hypergeometric function 1𝐹2

    def hyperg_1f2(self, a1, b1, b2, z):
        '''Non-regularized hypergeometric function 1𝐹2'''
        a1 = self.t(a1)
        b1 = self.t(b1)
        b2 = self.t(b2)
        z = self.t(z)
        return mp.hyp1f2(a1, b1, b2, z)


    # see  https://functions.wolfram.com/HypergeometricFunctions/
    # Hypergeometric1F2/25/01/


# 12.5.2 Regularized hypergeometric function 1𝐹2

    def hyperg_1f2r(self, a1, b1, b2, z):
        '''Regularized hypergeometric function 1𝐹2'''
        a1 = self.t(a1)
        b1 = self.t(b1)
        b2 = self.t(b2)
        z = self.t(z)
        res = mp.hyp1f2(a1, b1, b2, z)
        res = res / (mp.gamma(b1)*mp.gamma(b2))
        return res




# %%%  12.6 Scorer functions

# 12.6.1 Scorer function Gi

    def scorer_gi(self, z):
        '''Scorer function Gi'''
        z = self.t(z)
        return mp.scorergi(z)


# 12.6.2 Scorer function Hi(x)

    def scorer_hi(self, z):
        '''Scorer function Hi'''
        z = self.t(z)
        return mp.scorerhi(z)


# 12.6.3 Scorer function Gi'(x)

    def scorer_gi_prime(self, z):
        # Missing
        '''Scorer function Gi\' '''
        z = self.t(z)
        return mp.diff(lambda z: mp.scorergi(z), z)


# 12.6.4 Scorer function Hi'(x)

    def scorer_hi_prime(self, z):
        # Missing
        '''Scorer function Hi\' '''
        z = self.t(z)
        return mp.diff(lambda z: mp.scorerhi(z), z)



# %%%  12.7 Struve functions

# 12.7.1 Struve function 𝐻𝜈(𝑥)

    def struve_h(self, n, z):
        '''Struve function 𝐻𝜈(𝑥)'''
        n = self.t(n)
        z = self.t(z)
        return mp.struveh(n, z)


# 12.7.2 Struve function 𝐿𝜈(𝑥)

    def struve_l(self, n, z):
        '''Struve function 𝐿𝜈(𝑥)'''
        n = self.t(n)
        z = self.t(z)
        return mp.struvel(n, z)


# 21.7.3 Struve function K

    def struve_k(self, n, z):
        '''Struve function K'''
        n = self.t(n)
        z = self.t(z)
        return self.struve_h(n, z) - self.bessel_yv(n, z)


# 12.7.1 Struve function M

    def struve_m(self, n, z):
        '''Struve function M'''
        n = self.t(n)
        z = self.t(z)
        return self.struve_l(n, z) - self.bessel_iv(n, z)





# %%%  12.8 Anger, Weber and Lommel functions

# 12.8.1 Anger function J

    def anger_j(self, n, z):
        '''Anger function J'''
        n = self.t(n)
        z = self.t(z)
        return mp.angerj(n, z)


# 12.8.2 Weber function E

    def weber_e(self, n, z):
        '''Weber function E'''
        n = self.t(n)
        z = self.t(z)
        return mp.webere(n, z)



# 12.8.3 Lommel function 𝑆1

    def lommel_s1(self, mu, nu, z):
        '''Lommel function 𝑆1'''
        mu = self.t(mu)
        nu = self.t(nu)
        z = self.t(z)
        return mp.lommels1(mu, nu, z)


# 12.8.4 Lommel function 𝑆2

    def lommel_s2(self, mu, nu, z):
        '''Lommel function 𝑆2'''
        mu = self.t(mu)
        nu = self.t(nu)
        z = self.t(z)
        return mp.lommels2(mu, nu, z)


## Text
## Text
## Text
## Text
## Text
## Text
## Text
## Text
## Text
## Text
## Text
## Text









# %% 15 Algebra with random variables

# 12.1-12.2 is just text

# Helper functions

    def stirling1(self, r, j):
        return mp.stirling1(r, j)

    def stirling2(self, r, j):
        return mp.stirling2(r, j)



# %%% 12.3 Probability density function (pdf)


# 12.3.1 Calculating the pdf from the cdf

    def pdf_from_cdf(self):
        '''Calculates the pdf from the cdf'''
        return ctxm.pdf_from_cdf(self)

# 12.3.2 Calculating the pdf from the characteristic function

    def pdf_from_cf(self):
        '''Calculates the pdf from the characteristic function'''
        return ctxm.pdf_from_cf(self)


# %%% 12.4 Probability mass function (pmf)


# 12.4.1 Calculating the pmf from the cdf

    def pmf_from_cdf(self):
        '''Calculates the pmf from the cdf'''
        return ctxm.pmf_from_cdf(self)

# 12.4.2 Calculating the pmf from the characteristic function

    def pmf_from_cf(self):
        '''Calculates the pmf from the characteristic function'''
        return ctxm.pmf_from_cf(self)

# 12.4.3 Calculating the pmf from the factorial moments

    def pmf_from_factorialmoments(self):
        '''Calculates the pmf from the factorial moments'''
        return ctxm.pmf_from_factorialmoments(self)


# 12.4.4 Approximating the pmf with asymptotic expansions
    # no general function


# %%% 12.5 Cumulative distribution function (cdf)


# 12.5.1 Calculating the cdf from the pdf

    def cdf_from_pdf(self):
        '''Calculates the cdf from the pdf'''
        return ctxm.cdf_from_pdf(self)

# 12.5.2 Calculating the cdf from the pmf vector

    def cdf_from_pmf_vector(self):
        '''Calculates the cdf from the pmf vector'''
        return ctxm.cdf_from_pmf_vector(self)


# 12.5.3 Calculating the cdf from the characteristic function, continuous cdf

    def cdf_from_cf_continuous(self):
        '''Calculates the cdf from the characteristic function,
        continuous distribution'''
        return ctxm.cdf_from_cf_continuous(self)


# 12.5.4 Calculating the cdf from the characteristic function
    # (lattice distribution)

    def cdf_from_cf_lattice(self):
        '''Calculates the cdf from the characteristic function,
        lattice distribution'''
        return ctxm.cdf_from_cf_lattice(self)

# 12.5.5 Calculating the cdf from the factorial moments (lattice distributions)

    def cdf_from_factorial_moments_lattice(self):
        '''Calculates the cdf from the factorial moments,
        lattice distribution'''
        return ctxm.cdf_from_factorial_moments_lattice(self)


# %%% 12.6 Percentage point function


# 12.6.1 Calculating the percentage point function from the cdf

    def qtf_from_cdf(self):
        '''Calculates the percentage point function from the cdf'''
        return ctxm.qtf_from_cdf(self)


# 12.6.2 Approximating the pmf with asymptotic expansions
    # no general function


# %%% 12.7 Characteristic function


# 12.7.1 Calculating the characteristic function from the pdf

    def cf_from_pdf(self, cf):
        '''Calculates the characteristic function from the pdf,
        continuous distribution'''
        return ctxm.cf_from_pdf(self, cf)

# 12.7.2 Calculating the characteristic function from the pmf
    # (lattice distribution)

    def cf_from_pmf(self, cf):
        '''Calculates the characteristic function from the pmf,
        lattice distribution'''
        return ctxm.cf_from_pmf(self, cf)

# 12.7.3 Calculating the characteristic function from the percentage
    # point function

    def cf_from_qtf(self):
        '''Calculates the characteristic function from the percentage point
        function, continuous distribution'''
        return ctxm.cf_from_qtf(self)

# 12.7.4 Calculating the characteristic function from the raw moments

    def cf_from_rawmoments(self):
        '''Calculates the characteristic function from the raw moments,
        continuous distribution'''
        return ctxm.cf_from_rawmoments(self)


# %%% 12.8 Moment generating function


# 12.8.1 Calculating the moment-generating function from the pdf

    def mgf_from_pdf(self):
        '''Calculates the moment-generating function from the pdf,
        continuous distribution'''
        return ctxm.mgf_from_pdf(self)

# 12.8.2 Calculating the moment-generating function from the
    # characteristic function

    def mgf_from_cf(self):
        '''Calculates the moment-generating function from the characteristic
        function, continuous distribution'''
        return ctxm.mgf_from_cf(self)

# 12.8.3 Calculating the moment-generating function from the
    # cumulant-generating function

    def mgf_from_cgf(self):
        '''Calculates the moment-generating function from the
        cumulant-generating, continuous distribution'''
        return ctxm.mgf_from_cgf(self)

# 12.8.4 Calculating the moment-generating function from the
    # probability-generating function

    def mgf_from_pgf(self):
        '''Calculates the moment-generating function from the
        probability-generating, lattice distribution'''
        return ctxm.mgf_from_pgf(self)

# 12.8.5 Calculating the moment-generating function from the raw moments

    def mgf_from_rawmoments(self):
        '''Calculates the moment-generating function from the
        raw moments, continuous distribution'''
        return ctxm.mgf_from_rawmoments(self)

# 12.8.6 Calculating the moment-generating function from the pmf vector

    def mgf_from_pmf_vector(self, t, pmfvec):
        '''Calculates the moment-generating function from the
        pmf vector, lattice distribution'''
        return ctxm.mgf_from_pmf_vector(self, t, pmfvec)


# %%% 12.9 Cumulant generating function


# 12.9.1 Calculating the cumulant-generating function from the
    # characteristic function

    def cgf_from_cf(self):
        '''Calculates the cumulant-generating function from the characteristic
        function, continuous distribution'''
        return ctxm.cgf_from_cf(self)

# 12.9.2 Calculating the cumulant-generating function from the
    # moment-generating function

    def cgf_from_mgf(self):
        '''Calculates the cumulant-generating function from the
        moment-generating function, continuous distribution'''
        return ctxm.cgf_from_mgf(self)

# 12.9.3 Calculating the cumulant-generating function from the
    # probability-generating function

    def cgf_from_pgf(self):
        '''Calculates the cumulant-generating function from the
        probability-generating function, continuous distribution'''
        return ctxm.cgf_from_pgf(self)

# 12.9.4 Calculating the cumulant-generating function from the cumulants

    def cgf_from_cumulants(self):
        '''Calculates the cumulant-generating function from the
        cumulants, continuous distribution'''
        return ctxm.cgf_from_cumulants(self)

# 12.9.5 Calculating the cumulant-generating function from the pmf vector

    def cgf_from_pmf_vector(self, t, pmfvec):
        '''Calculates the cumulant-generating function from the
        pmf vector, lattice distribution'''
        return ctxm.cgf_from_pmf_vector(self, t, pmfvec)


# %%% 12.10 Probability generating function


# 12.10.1 Calculating the probability-generating function from the pmf vector

    def pgf_from_pmf_vector(self):
        '''Calculates the probability-generating function from the
        pmf vector, lattice distribution'''
        return ctxm.pgf_from_pmf_vector(self)

# 12.10.1 Calculating the probability-generating function from the
    # moment-generating function

    def pgf_from_mgf(self):
        '''Calculates the probability-generating function from the
        moment-generating function, lattice distribution'''
        return ctxm.pgf_from_mgf(self)


# %%% 12.11 Factorial Moments


# 12.11.1 Calculating the factorial moments from the raw moments

    def factorialmoments_from_rawmoments(self, mraw):
        '''Calculates the factorial moments from the raw moments,
        lattice distribution'''
        return ctxm.factorialmoments_from_rawmoments(self, mraw)

# 12.11.2 Calculating the factorial moments from the cumulants

    def factorialmoments_from_cumulants(self, mraw):
        '''Calculates the factorial moments from the raw moments,
        lattice distribution'''
        return ctxm.factorialmoments_from_cumulants(self, mraw)


# %%% 12.12 Raw Moments


# 12.12.1 Calculating the raw moments from the pdf

    def rawmoments_from_pdf(self, pdf):
        '''Calculates the raw moments from the pdf'''
        return ctxm.rawmoments_from_pdf(self, pdf)

# 12.12.2 Calculating the raw moments from the pmf vector

    def rawmoments_from_pmfvector(self, x, nl, order, show=False):
        '''Calculates the raw moments from the pmf vector'''
        return ctxm.rawmoments_from_pmfvector(self, x, nl, order, show)

# 12.12.3 Calculating the raw moments from the factorial moments

    def rawmoments_from_factorialmoments(self, mfac):
        '''Calculates the raw moments from the factorial moments'''
        return ctxm.rawmoments_from_factorialmoments(self, mfac)

# 12.12.4 Calculating the raw moments from the central moments
    def rawmoments_from_centralmoments(self, mu):
        '''Calculates the raw moments from the central moments'''
        return ctxm.rawmoments_from_centralmoments(self, mu)

# 12.12.4 Calculating the raw moments from the central moments
    def rawmoments_from_centralmoments_list(self, mu, mean):
        '''Calculates the raw moments from the central moments'''
        return ctxm.rawmoments_from_centralmoments_list(self, mu, mean)

# 12.12.5 Calculating the raw moments from the cumulants

    def rawmoments_from_cumulants(self, kappa):
        '''Calculates the raw moments from the cumulants'''
        return ctxm.rawmoments_from_cumulants(self, kappa)

    def rawmoments_from_cumulants_list(self, kappa):
        '''Calculates the raw moments from the cumulants'''
        return ctxm.rawmoments_from_cumulants_list(self, kappa)

# 12.12.6 Calculating the raw moments from the moment-generating function

    def rawmoments_from_mgf(self):
        '''Calculates the raw moments from the moment-generating function'''
        return ctxm.rawmoments_from_mgf(self)

# 12.12.7 Calculating the raw moments from the characteristic function

    def rawmoments_from_cf(self):
        '''Calculates the raw moments from the characteristic function'''
        return ctxm.rawmoments_from_cf(self)

# 12.12.8 Calculating the raw moments from the probability-generating function

    def rawmoments_from_pgf(self):
        '''Calculates the raw moments from the probability-generating
        function'''
        return ctxm.rawmoments_from_pgf(self)


# %%% 12.13 Central Moments

# 12.12.1 Calculating the central moments from the factorial moments

    def centralmoments_from_factorialmoments(self, mfac):
        '''Calculates the central moments from the factorial moments'''
        return ctxm.centralmoments_from_factorialmoments(self, mfac)

# 12.12.1 Calculating the central moments from the raw moments

    def centralmoments_from_rawmoments(self, mraw):
        '''Calculates the central moments from the raw moments'''
        return ctxm.centralmoments_from_rawmoments(self, mraw)

# 12.12.2 Calculating the central moments from the cumulants

    def centralmoments_from_cumulants(self):
        '''Calculates the central moments from the cumulants'''
        return ctxm.centralmoments_from_cumulants(self)


# %%% 12.14 Cumulants

# 12.14.1 Calculating the cumulants from the pmf vector

    def cumulants_from_pmfvector(self, x, nl, order, show=False):
        '''Calculates the cumulants from the pmf vector'''
        return ctxm.cumulants_from_pmfvector(self, x, nl, order, show)

# 12.14.2 Calculating the cumulants from the factorial moments

    def cumulants_from_factorialmoments(self, mfac):
        '''Calculates the cumulants from the factorial moments'''
        return ctxm.cumulants_from_factorialmoments(self, mfac)

# 12.14.3 Calculating the cumulants from the raw moments

    def cumulants_from_rawmoments(self, mu):
        '''Calculates the cumulants from the raw moments'''
        return ctxm.cumulants_from_rawmoments(self, mu)

    def cumulants_from_rawmoments_list(self, mu):
        '''Calculates the cumulants from the raw moments'''
        return ctxm.cumulants_from_rawmoments_list(self, mu)

# 12.14.4 Calculating the cumulants from the central moments

    def cumulants_from_centralmoments(self, mu):
        '''Calculates the cumulants from the central moments'''
        return ctxm.cumulants_from_centralmoments(self, mu)

    def cumulants_from_centralmoments_list(self, mu, mean):
        '''Calculates the cumulants from the central moments'''
        return ctxm.cumulants_from_centralmoments_list(self, mu, mean)

# 12.14.5 Calculating the cumulants from the cumulant-generating function

    def cumulants_from_cgf(self, cgf):
        '''Calculates the cumulants from the cumulant-generating function'''
        return ctxm.cumulants_from_cgf(self, cgf)


# 12.15-12.18 is just text






# %% 16 Base class for random variables with univariate distribution functions
    # Implemented in dist_base.py


# %% 17 Base class for random variables with univariate continuous distribution
    # functions
    # Implemented in dist_base.py


# %% 18 Base class for random variables with univariate discrete distribution
    # functions
    # Implemented in dist_base.py



# %% 108 Series and integrals


# %%% 8.1 Finite series algorithms for selected distributions


# 8.1.1 Central 𝜒2 distribution, cdf (integer degrees of freedom)

    def chi2_cohen_cdf(self, x, nu, cdf=True):
        '''Returns the Central 𝜒2 distribution, cdf
        (integer degrees of freedom)'''
        if cdf:
            return ctxm.chi2_cohen_cdf(self, x, nu)
        else:
            return 1-ctxm.chi2_cohen_cdf(self, x, nu)


# 8.1.2 Central Student 𝑡 distribution, cdf (integer degrees of freedom)

    def student_t_owen_cdf(self, x, nu, cdf=True):
        '''Returns the Central Student 𝑡 distribution, cdf
        (integer degrees of freedom)'''
        if cdf:
            return ctxm.student_t_owen_cdf(self, x, nu)
        else:
            return 1-ctxm.student_t_owen_cdf(self, x, nu)


# 8.1.3 Central Fisher 𝐹 distribution, cdf (integer degrees of freedom)

    def fisher_f_seber_cdf(self, x, m, n, cdf=True):
        '''Returns the Central Fisher 𝐹 distribution, cdf
        (integer degrees of freedom)'''
        if cdf:
            return ctxm.fisher_f_seber_cdf(self, x, m, n)
        else:
            return 1-ctxm.fisher_f_seber_cdf(self, x, m, n)


# 8.1.4 Central Beta distribution, cdf (2𝑎 an integer, 2𝑏 an integer)

    def beta_seber_cdf(self, x, a, b, cdf=True):
        '''Returns the Central Beta distribution, cdf
        (2𝑎 an integer, 2𝑏 an integer)'''
        if cdf:
            return ctxm.beta_seber_cdf(self, x, a, b)
        else:
            return 1-ctxm.beta_seber_cdf(self, x, a, b)


# 8.1.5 Noncentral 𝜒2 distribution, cdf (integer degrees of freedom)

    def chi2_nc_cohen_cdf(self, x, nu, lambda1, cdf=True):
        '''Returns the Noncentral 𝜒2 distribution, cdf
        (integer degrees of freedom)'''
        if cdf:
            return ctxm.chi2_nc_cohen_cdf(self, x, nu, lambda1)
        else:
            return 1-ctxm.chi2_nc_cohen_cdf(self, x, nu, lambda1)


# 8.1.6 Noncentral Student 𝑡 distribution, cdf (integer degrees of freedom)

    def student_t_nc_owen_cdf(self, x, nu, delta, cdf=True):
        '''Returns the Noncentral Student 𝑡 distribution, cdf
        (integer degrees of freedom)'''
        if cdf:
            return ctxm.student_t_nc_owen_cdf(self, x, nu, delta)
        else:
            return 1-ctxm.student_t_nc_owen_cdf(self, x, nu, delta)


# 8.1.7 Noncentral Fisher 𝐹 distribution, cdf (𝑚 an even integer)

    def fisher_f_nc_seber_cdf(self, x, nu1, nu2, nc, cdf=True):
        '''Returns the Noncentral Fisher 𝐹 distribution, cdf
        (𝑚 an even integer)'''
        if cdf:
            return ctxm.fisher_f_nc_seber_cdf(self, x, nu1, nu2, nc)
        else:
            return 1-ctxm.fisher_f_nc_seber_cdf(self, x, nu1, nu2, nc)


# 8.1.8 Noncentral Beta distribution, cdf (𝑏 an integer)

    def beta_nc_seber_cdf(self, x, a, b, nc, cdf=True):
        '''Returns the Noncentral Beta distribution, cdf
        (𝑏 an integer)'''
        if cdf:
            return ctxm.beta_nc_seber_cdf(self, x, a, b, nc)
        else:
            return 1-ctxm.beta_nc_seber_cdf(self, x, a, b, nc)


# 8.1.9 Pearson’s 𝜌 distribution, pdf (integer N)

    def pearson_rho_nc_owen_pdf(self, r, N, rho):
        '''Returns Pearson’s 𝜌 distribution, pdf (integer N)'''
        return ctxm.pearson_rho_nc_owen_pdf(self, r, N, rho,)


# 8.1.10 Pearson’s 𝜌 distribution, cdf (integer N)

    def pearson_rho_nc_owen_cdf(self, r, N, rho, cdf=True):
        '''Returns Pearson’s 𝜌 distribution, cdf (integer N)'''
        if cdf:
            return ctxm.pearson_rho_nc_owen_cdf(self, r, N, rho,)
        else:
            return 1-ctxm.pearson_rho_nc_owen_cdf(self, r, N, rho,)


# 8.1.11 Fisher’s 𝑅2 distribution, cdf (finite sum for odd 𝑁 − 𝑝)

    def fisher_r2_gd1_cdf(self, x, p, N, Rho2, cdf=True):
        '''Returns Fisher’s 𝑅2 distribution, cdf (finite sum for odd 𝑁 − 𝑝)'''
        if cdf:
            return ctxm.fisher_r2_gd1_cdf(self, x, p, N, Rho2)
        else:
            return 1-ctxm.fisher_r2_gd1_cdf(self, x, p, N, Rho2)


# 8.1.12 Roy’s largest root distribution, pdf, cdf and sf

    def roy_pdf_cdf_sf(self, x, p, n1, n2):
        '''Returns Roy’s largest root distribution, pdf, cdf and sf'''
        return ctxm.roy_pdf_cdf_sf(self, x, p, n1, n2)


# %%% 8.2 Infinite sums algorithms for selected functions and distributions


# 8.2.1 Incomplete gamma function, continued fractions (Peizer)

    def gamma_peizer_cdf_sf_pdf(self, a, x):
        '''Returns the Incomplete gamma function,
        continued fractions (Peizer)'''
        return ctxm.gamma_peizer_cdf_sf_pdf(self, a, x)


# 8.2.2 Incomplete gamma function, asymptotic expansion (Paris)

    def gamma_paris_cdf_sf(self, a, x, n=10):
        '''Returns the Incomplete gamma function,
        asymptotic expansion (Paris)'''
        return ctxm.gamma_paris_cdf_sf(self, a, x, n)


# 8.2.3 Incomplete beta function, continued fractions (Peizer)

    def beta_peizer_cdf_sf_pdf(self, a, b, q, p):
        '''Returns the Incomplete beta function, continued fractions
        (Peizer)'''
        return ctxm.beta_peizer_cdf_sf_pdf(self, a, b, q, p)


# 8.2.4 Noncentral 𝜒2 distribution, pdf, cdf and sf (Boost)

    def chi2_nc_benton_cdf_sf(self, x, n, lambda1, cdf=True):
        '''Returns the Noncentral 𝜒2 distribution, pdf, cdf and sf (Boost)'''
        return ctxm.chi2_nc_benton_cdf_sf(self, x, n, lambda1, cdf)


# 8.2.5 Noncentral Student 𝑡 distribution, pdf, cdf and sf (Boost)

    def student_t_nc_benton_cdf_sf(self, x, nu, delta, cdf=True):
        '''Returns the Noncentral Student 𝑡 distribution,
        pdf, cdf and sf (Boost)'''
        return ctxm.student_t_nc_benton_cdf_sf(self, x, nu, delta, cdf)


# 8.2.6 Noncentral Beta distribution, pdf, cdf and sf (Boost)

    def beta_nc_benton_cdf_sf(self, x, a, b, lambda1, cdf=True):
        '''Returns the Noncentral Beta distribution, pdf, cdf and sf (Boost)'''
        return ctxm.beta_nc_benton_cdf_sf(self, x, a, b, lambda1, cdf)


# 8.2.7 Noncentral F distribution, pdf, cdf and sf (Boost)

    def fisher_f_nc_benton_cdf_sf(self, x, m, n, lambda1, cdf=True):
        '''Returns the Noncentral F distribution, pdf, cdf and sf (Boost)'''
        return ctxm.fisher_f_nc_benton_cdf_sf(self, x, m, n, lambda1, cdf)


# 8.2.8 Pearson’s 𝜌 distribution, cdf and sf (Hotelling’s series)

    def pearson_rho_nc_ht_cdf(self, r, N, rho):
        '''Returns the Pearson’s 𝜌 distribution, cdf and sf
        (Hotelling’s series)'''
        return ctxm.pearson_rho_nc_ht_cdf(self, r, N, rho)


# 8.2.9 Pearson’s 𝜌 distribution, cdf and sf (Guenther’s series)

    def pearson_rho_nc_gt_cdf(self, r, N, rho):
        '''Returns the Pearson’s 𝜌 distribution, cdf and sf
        (Hotelling’s series)'''
        return ctxm.pearson_rho_nc_gt_cdf(self, r, N, rho)


# 8.2.10 Fisher’s 𝑅2 distribution, pdf (Gurland)

    def fisher_r2_gd2_cdf(self, x, p, N, rho2):
        '''Returns the Fisher’s 𝑅2 distribution, pdf (Gurland)'''
        return ctxm.fisher_r2_gd2_cdf(self, x, p, N, rho2)


#  8.3 Finite series for lattice distributions, based on factorial moments

    def demo_factorial_moments_pdf(self):
        '''Returns  a finite series for lattice distributions, based on
        factorial moments'''
        print("demo_bell_shaped")

    def demo_factorial_moments_cdf(self):
        '''Returns  a finite series for lattice distributions, based on
        factorial moments'''
        print("demo_bell_shaped")


# 8.4 Efficient integration of bell-shaped functions

    def demo_bell_shaped(self):
        '''Returns Efficient integration of bell-shaped functions'''
        print("demo_bell_shaped")


# %%% 8.5 Verified numerical integration


# 8.5.1 Verified Integration

    def quad_verified(self, f, a, b, epsabsStart, alpha=1, beta=1,
                      verbose=False):
        '''Returns Verified Integration'''
        return ctxm.quad_verified(self, f, a, b, epsabsStart, alpha, beta,
                                  verbose)


# 8.5.2 Error function

    def real_quad_erf(self, x):
        '''Returns the Error function via Verified Integration'''
        return ctxm.real_quad_erf(self, x)


# 8.5.3 Lower non-normalised incomplete gamma function

    def real_quad_gamma_lower(self, a, x):
        '''Returns the Lower non-normalised incomplete gamma function via
        Verified Integration'''
        return ctxm.real_quad_gamma_lower(self, a, x)


# 8.5.4 Real upper non-normalised incomplete gamma function

    def real_quad_gamma_upper(self, a, x):
        '''Returns the Real upper non-normalised incomplete gamma function via
        Verified Integration'''
        return ctxm.real_quad_gamma_upper(self, a, x)


# 8.5.5 Normalised incomplete beta function

    def real_quad_ibeta(self, a, b, x):
        '''Returns the Normalised incomplete beta function via
        Verified Integration'''
        return ctxm.real_quad_ibeta(self, a, b, x)


# 8.5.6 Non-central chi-square cdf and sf (Chow)

    def chi_squared_nc_quad_cdf(self, n, x, l):
        '''Returns the Non-central chi-square cdf and sf (Chow) via
        Verified Integration'''
        return ctxm.chi_squared_nc_quad_cdf(self, n, x, l)


# 8.5.7 Marcum 𝑄 function

    def marcumq_quad(self, a, b):
        '''Returns the Marcum 𝑄 function via Verified Integration'''
        b = self.t(b)
        a = self.t(a)
        res = ctxm.marcumq_quad(self, a, b)
        return res


# 8.5.8 Owen’s 𝑇 function

    def owent(self, h, a):
        '''Returns Owen’s 𝑇 function via Verified Integration'''
        h = self.t(h)
        a = self.t(a)
        res = ctxm.owent_quad(self, h, a)
        return res


# %%% 8.6 Numerical Fourier transform and its inverse: continuous distributions

# 8.6.1 Central Chi-square: pdf, cdf, sf

    def chi_squared_gp(self):
        '''Returns the Central Chi-square: pdf, cdf, sf via Fourier
        transform'''
        return ctxm.chi_squared_gp(self)


# 8.6.2 Wilks’ Lambda distribution: pdf, cdf and sf

    def wilks_lambda_gp(self):
        '''Returns the Wilks’ Lambda distribution: pdf, cdf, sf
        via Fourier transform'''
        return ctxm.wilks_lambda_gp(self)


# 8.6.3 Distribution of the product of independent beta variates: pdf, cdf and
    # sf

    def log_beta_prod_gp(self):
        '''Returns the Distribution of the product of independent beta
        variates: pdf, cdf, sf via Fourier transform'''
        return ctxm.log_beta_prod_gp(self)


# 8.6.4 Box-Davis distribution: pdf, cdf and sf

    def log_box_davis_gp(self):
        '''Returns the Box-Davis distribution:
        pdf, cdf, sf via Fourier transform'''
        return ctxm.log_box_davis_gp(self)


# 8.6.5 Noncentral Chi-square distribution: pdf, cdf, sf

    def chi_squared_nc_gp(self):
        '''Returns the Noncentral Chi-square distribution:
        pdf, cdf, sf via Fourier transform'''
        return ctxm.chi_squared_nc_gp(self)


# 8.6.6 Non-central Beta distribution: pdf, cdf and sf

    def log1mbeta_nc_gp(self):
        '''Returns the Non-central Beta distribution:
        pdf, cdf, sf via Fourier transform'''
        return ctxm.log1mbeta_nc_gp(self)


# 8.6.7 Fisher’s 𝑅2 distribution: pdf, cdf and sf

    def fisher_log1mr2_gp(self):
        '''Returns Fisher’s 𝑅2 distribution:
        pdf, cdf, sf via Fourier transform'''
        return ctxm.fisher_log1mr2_gp(self)


# 8.6.8 Noncentral Wilks’ Λ distribution: MANOVA, pdf, cdf and sf

    def wilks_lambda_glm_gp(self):
        '''Returns the Noncentral Wilks’ Λ distribution: MANOVA,:
        pdf, cdf, sf via Fourier transform'''
        return ctxm.wilks_lambda_glm_gp(self)


# 8.6.9 Noncentral Wilks’ Λ distribution: Independence, pdf, cdf and sf

    def wilks_lambda_ind_gp(self):
        '''Returns the Noncentral Wilks’ Λ distribution: Independence,:
        pdf, cdf, sf via Fourier transform'''
        return ctxm.wilks_lambda_ind_gp(self)


# %%% 8.7 Numerical Fourier transform and its inverse: discrete distributions


# 8.8.1 Binomial distribution: pmf, cdf, sf

    def binomial_ft(self):
        '''Returns the Binomial distribution:
        pmf, cdf, sf via Fourier transform'''
        return ctxm.binomial_ft(self)


# 8.8.2 Wilcoxon distribution: pmf, cdf, sf

    def wilcoxon_ft(self):
        '''Returns the Wilcoxon distribution:
        pmf, cdf, sf via Fourier transform'''
        return ctxm.wilcoxon_ft(self)


# %% 109 Pmf vectors, sums and integrals


# %%%  9.1 Basic discrete (lattice) distribution functions


# 9.1.1 Poisson distribution, pmf vector

    def poisson_pmf_vector(self, lambda1, count=20):
        '''Returns the Poisson distribution, pmf vector'''
        return ctxm.poisson_pmf_vector(self, lambda1, count)

# 9.1.2 Binomial distribution, pmf vector

    def binomial_pmf_vector(self, n, p):
        '''Returns the Binomial distribution, pmf vector'''
        return ctxm.binomial_pmf_vector(self, n, p)

# 9.1.3 Negative binomial distribution, pmf vector

    def negbinom_pmf_vector(self, r, p, count=20):
        '''Returns the Negative binomial distribution, pmf vector'''
        return ctxm.negbinom_pmf_vector(self, r, p, count)

# 9.1.4 Hypergeometric distribution, pmf vector

    def hypergeo_pmf_vector(self, r, n, NN):
        '''Returns the Hypergeometric distribution, pmf vector'''
        return ctxm.hypergeo_pmf_vector(self, r, n, NN)


# 9.1.5 Noncentral hypergeometric distribution (Fisher), pmf vector

    def hypergeo_nc_pmf_vector(self, N):
        '''Returns the Noncentral hypergeometric distribution (Fisher),
        pmf vector'''
        return ctxm.hypergeo_nc_pmf_vector(self, N)


# %%%  9.2 Discrete (lattice) distribution functions related to (stratified)
    # rank tests


# 9.2.1 Sign test distribution (under 𝐻0), pmf vector

    def signtest_pmf_vector(self, N):
        '''Returns the Sign test distribution (under 𝐻0), pmf vector'''
        return ctxm.signtest_pmf_vector(self, N)


# 9.2.2 Wilcoxon 𝑇 distribution (under 𝐻0), pmf vector

    def wilcoxon_pmf_vector(self, N):
        '''Returns the Wilcoxon 𝑇 distribution (under 𝐻0), pmf vector'''
        return ctxm.wilcoxon_pmf_vector(self, N)

    def wilcoxon_full_vector(self, N, cdf=False, show=False, start=None,
                             stop=None):
        '''Returns the Wilcoxon 𝑇 distribution (under 𝐻0), pmf vector'''
        return ctxm.wilcoxon_full_vector(self, N, cdf, show, start, stop)


# 9.2.3 Wilcoxon 𝑇 distribution (under Bennett alternatives), pmf vector

    def wilcoxon_bennett_pmf_vector(self, N):
        '''Returns the Wilcoxon 𝑇 distribution (under Bennett alternatives),
        pmf vector'''
        return ctxm.poisson_pmf_vector(self, N)


# 9.2.4 Kendall 𝑆 (or tau) distribution (under 𝐻0), pmf vector

    def kendall_tau_pmf_vector(self, n):
        '''Returns the Kendall 𝑆 (or tau) distribution (under 𝐻0),
        pmf vector'''
        return ctxm.kendall_tau_pmf_vector(self, n)

    def kendall_full_vector(self, N, cdf=False, show=False, start=None,
                            stop=None):
        '''Returns the Kendall 𝑆 (or tau) distribution (under 𝐻0),
        pmf vector'''
        return ctxm.kendall_full_vector(self, N, cdf, show, start, stop)


# 9.2.5 Mann-Whitney 𝑈 distribution (under 𝐻0), pmf vector

    def mann_whitney_u_pmf_vector(self, m, n):
        '''Returns the Mann-Whitney 𝑈 distribution (under 𝐻0), pmf vector'''
        return ctxm.mann_whitney_u_pmf_vector(self, m, n)


# 9.2.6 Mann-Whitney 𝑈 distribution (under Lehmann alternatives), pmf vector

    def mannwhitney_u_lehmann_pmf_vector(self, kValue, N1, n2):
        '''Returns the Mann-Whitney 𝑈 distribution (under Lehmann
        alternatives), pmf vector'''
        return ctxm.mannwhitney_u_lehmann_pmf_vector(self, kValue, N1, n2)


# 9.2.7 Mann-Whitney 𝑈 distribution (under Milton alternatives), pmf vector

    def mannwhitney_u_milton_pmf_vector(self, m, n):
        '''Returns the Mann-Whitney 𝑈 distribution (under Milton alternatives),
        pmf vector'''
        return ctxm.mannwhitney_u_milton_pmf_vector(self, m, n)

    def milton_pmf(self, n, delta):
        '''Returns the Mann-Whitney 𝑈 distribution (under Milton alternatives),
        pmf vector'''
        return ctxm.milton_pmf(self, n, delta)


# 9.2.8 Jonckheere-Terpsta 𝑆 distribution (under 𝐻0), pmf vector

    def jterpsta_s_pmf_vector(self, k, n):
        '''Returns the Jonckheere-Terpsta 𝑆 distribution (under 𝐻0),
        pmf vector'''
        return ctxm.jterpsta_s_pmf_vector(self, k, n)


# 9.2.9 Spearman 𝜌 distribution (under 𝐻0), pmf vector

    def spearman_rho_pmf_vector(self, k, Order):
        '''Returns the Spearman 𝜌 distribution (under 𝐻0), pmf vector'''
        return ctxm.spearman_rho_pmf_vector(self, k, Order)


# 9.2.10 Page 𝐿 distribution (under 𝐻0), pmf vector

    def page_l_pmf_vector(self, k, n):
        '''Returns the Page 𝐿 distribution (under 𝐻0), pmf vector'''
        return ctxm.page_l_pmf_vector(self, k, n)


# 9.2.11 Quade 𝐿 distribution (under 𝐻0), pmf vector

    def quade_l_pmf_vector(self, k, n):
        '''Returns the Quade 𝐿 distribution (under 𝐻0), pmf vector'''
        return ctxm.quade_l_pmf_vector(self, k, n)


# %%%  9.3 Discrete (non-lattice) distribution functions related to rank tests


# 9.3.1 Cochran 𝑆 distribution (under 𝐻0), pmf vector

    def cochran_s_pmf_vector(self, m, n):
        '''Returns the Cochran 𝑆 distribution (under 𝐻0), pmf vector'''
        return ctxm.cochran_s_pmf_vector(self, m, n)


# 9.2.2 Friedman 𝑆 distribution (under 𝐻0), pmf vector

    def friedman_s_pmf_vector(self, GetWhat, sum2, n, Quade, Mode, Mode2):
        '''Returns the Friedman 𝑆 distribution (under 𝐻0), pmf vector'''
        return ctxm.friedman_s_pmf_vector(self, GetWhat, sum2, n, Quade, Mode,
                                          Mode2)


# 9.3.3 Quade 𝑆 distribution (under 𝐻0), pmf vector

    def quade_s_pmf_vector(self, m, n):
        '''Returns the Quade 𝑆 distribution (under 𝐻0), pmf vector'''
        return ctxm.quade_s_pmf_vector(self, m, n)


# 9.3.4 Kruskal-Wallis 𝐻 distribution (under 𝐻0), pmf vector

    def kruskal_wallis_h_pmf_vector(self, n):
        '''Returns the Kruskal-Wallis 𝐻 distribution (under 𝐻0), pmf vector'''
        return ctxm.kruskal_wallis_h_pmf_vector(self, n)





# %% 110 Asymptotic expansions

# %%% 10.1 Edgeworth and Cornish-Fisher expansions: continuous distributions


#   10.1.1 Edgeworth expansion: general approximation to the pdf, cdf and sf

    def edgeworth(self, x, order, kappa):
        '''Returns the Edgeworth expansion: general approximation to the
        pdf, cdf and sf'''
        return ctxm.edgeworth(self, x, order, kappa)


#   10.1.2 Cornish-Fisher expansion: general approximation to the qtf and isf

    def cornish_fisher(self, LeftTail, RightTail, kappa, nord):
        '''Returns the Cornish-Fisher expansion: general approximation to the
        qtf and isf'''
        return ctxm.cornish_fisher(self, LeftTail, RightTail, kappa, nord)


#    def CalcCornish(self, LeftTail, RightTail, mean, sigma, kappa, nord):
#        result = ctxm.CalcCornish(self, LeftTail, RightTail, mean, sigma,
    # kappa, nord)
#        return result


#   10.1.3 Central Chi-squared distribution

    def chi2_ecf(self, x, n, order, verbose):
        '''Returns the Central Chi-square distribution, pdf, cdf and sf
        calculated via ecf'''
        return ctxm.chi2_ecf(self, x, n, order, verbose)


#   10.1.4 Chi-squared distribution: qtf and isf

    def chi2_ecf_inv(self, L1, R1, n, order, verbose):
        '''Returns the Central Chi-square distribution, qtf and isf,
        calculated via ecf_inv'''
        return ctxm.chi2_ecf_inv(self, L1, R1, n, order, verbose)


#    def chi_squared_cumulants(self, k, df):
#        return ctxm.chi_squared_cumulants(self, k, df)


#  10.1.5 Distribution of the logarithm of a 𝜒2 random variable: pdf, cdf
    # and sf

    def logrv_chi2_ecf(self):
        '''Returns the Distribution of the logarithm of a 𝜒2 random variable,
        pdf, cdf and sf, calculated via ecf'''
        return ctxm.logrv_chisquared_ecf(self)

#  10.1.6 Distribution of the logarithm of a 𝜒2 random variable: qtf and isf

    def logrv_chi2_ecf_inv(self):
        '''Returns the Distribution of the logarithm of a 𝜒2 random variable,
        qtf and isf, calculated via ecf_inv'''
        return ctxm.logrv_chisquared_ecf_inv(self)


#  10.1.7 Fisher 𝑧 distribution: pdf, cdf and sf

    def fisher_z_ecf(self):
        '''Returns the Fisher 𝑧 distribution,
        pdf, cdf and sf, calculated via ecf'''
        return ctxm.fisher_z_ecf(self)

#  10.1.8 Fisher 𝑧 distribution: qtf and isf

    def fisher_z_ecf_inv(self):
        '''Returns the Fisher 𝑧 distribution,
        qtf and isf, calculated via ecf_inv'''
        return ctxm.fisher_z_ecf_inv(self)


#  10.1.9 Distribution of the negative logarithm of a beta variable: pdf, cdf
    # and sf

    def logrv_beta_ecf_pdf(self):
        '''Returns the Distribution of the negative logarithm of a beta
        variable, pdf, cdf and sf, calculated via ecf'''
        return ctxm.logrv_beta_ecf_pdf(self)

#  10.1.10 Distribution of the negative logarithm of a beta variable: qtf and
    # isf

    def logrv_beta_ecf_qtf(self):
        '''Returns the Distribution of the negative logarithm of a beta
        variable, qtf and isf, calculated via ecf_inv'''
        return ctxm.logrv_beta_ecf_qtf(self)


#  10.1.11 Wilks’ Lambda distribution: pdf, cdf and sf

    def wilks_lambda_ecf(self):
        '''Returns Wilks’ Lambda distribution,
        pdf, cdf and sf, calculated via ecf'''
        return ctxm.wilks_lambda_ecf(self)

#  10.1.12 Wilks’ Lambda distribution: qtf and isf

    def wilks_lambda_ecf_inv(self):
        '''Returns Wilks’ Lambda distribution,
        qtf and isf, calculated via ecf_inv'''
        return ctxm.wilks_lambda_ecf_inv(self)


#  10.1.13 Pillai’s 𝑉 distribution: pdf, cdf and sf

    def pillai_v_ecf(self):
        '''Returns Pillai’s 𝑉 distribution,
        pdf, cdf and sf, calculated via ecf'''
        return ctxm.pillai_v_ecf(self)

#  10.1.14 Pillai’s 𝑉 distribution: qtf and isf

    def pillai_v_ecf_inv(self):
        '''Returns Pillai’s 𝑉 distribution,
        qtf and isf, calculated via ecf_inv'''
        return ctxm.pillai_v_ecf_inv(self)

    def pillai_v_moments(self, k, p, n1, n2):
        '''Returns the moments of Pillai’s 𝑉 distribution.'''
        return ctxm.pillai_v_moments(self, k, p, n1, n2)


#  10.1.15 Hotelling’s 𝑇2 distribution: pdf, cdf and sf

    def hotelling_t2_ecf(self):
        '''Returns Hotelling’s 𝑇2 distribution,
        pdf, cdf and sf, calculated via ecf'''
        return ctxm.hotelling_t2_ecf(self)

#  10.1.16 Hotelling’s 𝑇2 distribution: qtf and isf

    def hotelling_t2_ecf_inv(self):
        '''Returns Hotelling’s 𝑇2 distribution,
        qtf and isf, calculated via ecf_inv'''
        return ctxm.hotelling_t2_ecf_inv(self)

    def hotelling_t2_moments(self, k, p, n1, n2):
        '''Returns the moments of Hotelling’s 𝑇2 distribution.'''
        return ctxm.hotelling_t2_moments(self, k, p, n1, n2)


#  10.1.17 Distribution of the product of independent beta variates: pdf, cdf
    # and sf

    def beta_product_ecf(self):
        '''Returns the Distribution of the product of independent beta
        variates, pdf, cdf and sf, calculated via ecf'''
        return ctxm.beta_product_ecf(self)

#  10.1.18 Distribution of the product of independent beta variates:
    # qtf and isf

    def beta_product_ecf_inv(self):
        '''Returns the Distribution of the product of independent beta
        variates, qtf and isf, calculated via ecf_inv'''
        return ctxm.beta_product_ecf_inv(self)


#  10.1.19 Box-Davis distribution (covariance matrices): pdf, cdf and sf

    def box_davis_ecf(self):
        '''Returns the Distribution of the product of independent beta
        variates, pdf, cdf and sf, calculated via ecf'''
        return ctxm.box_davis_ecf(self)

#  10.1.20 Box-Davis distribution (covariance matrices): qtf and isf

    def box_davis_ecf_inv(self):
        '''Returns the Distribution of the product of independent beta
        variates, qtf and isf, calculated via ecf_inv'''
        return ctxm.box_davis_ecf_inv(self)


#  10.1.21 Noncentral chi-squared distribution: pdf, cdf and sf

    def chi_squared_nc_ecf(self, x, n, lambda1, order, verbose):
        '''Returns the Noncentral chi-squared distribution,
        pdf, cdf and sf, calculated via ecf'''
        return ctxm.chi_squared_nc_ecf(self, x, n, lambda1, order, verbose)

#  10.1.22 Noncentral chi-squared distribution: qtf and isf

    def chi_squared_nc_ecf_inv(self):
        '''Returns the Noncentral chi-squared distribution,
        qtf and isf, calculated via ecf_inv'''
        return ctxm.chi_squared_nc_ecf_inv(self)


#  10.1.23 Noncentral 𝑡-distribution: pdf, cdf and sf

    def student_t_nc_ecf(self):
        '''Returns the Noncentral 𝑡-distribution,
        pdf, cdf and sf, calculated via ecf'''
        return ctxm.student_t_nc_ecf(self)

#  10.1.24 Noncentral 𝑡-distribution: qtf and isf

    def student_t_nc_ecf_inv(self):
        '''Returns the Noncentral 𝑡-distribution,
        qtf and isf, calculated via ecf_inv'''
        return ctxm.student_t_nc_ecf_inv(self)


#  10.1.25 Noncentral 𝐹-distribution: pdf, cdf and sf

    def fisher_f_nc_ecf(self):
        '''Returns the Noncentral 𝐹-distribution,
        pdf, cdf and sf, calculated via ecf'''
        return ctxm.fisher_f_nc_ecf(self)

#  10.1.26 Noncentral 𝐹-distribution: qtf and isf

    def fisher_f_nc_ecf_inv(self):
        '''Returns the Noncentral 𝐹-distribution,
        qtf and isf, calculated via ecf_inv'''
        return ctxm.fisher_f_nc_ecf_inv(self)

#    def fisher_f_nc_moments(self, k, n1, n2, lambda1):
#        return ctxm.fisher_f_nc_moments(self, k, n1, n2, lambda1)


#  10.1.27 Doubly noncentral 𝑡-distribution: pdf, cdf and sf

    def student_t_nc2_ecf(self):
        '''Returns the Doubly noncentral 𝑡-distribution,
        pdf, cdf and sf, calculated via ecf'''
        return ctxm.student_t_nc2_ecf(self)

#  10.1.28 Doubly noncentral 𝑡-distribution: qtf and isf
    def student_t_nc2_ecf_inv(self):
        '''Returns the Doubly noncentral 𝑡-distribution,
        qtf and isf, calculated via ecf_inv'''
        return ctxm.student_t_nc2_ecf_inv(self)

#    def student_t_nc2_moments(self, k, n, delta, theta):
#        return ctxm.student_t_nc2_moments(self, k, n, delta, theta)


#  10.1.29 Doubly noncentral 𝐹-distribution: pdf, cdf and sf

    def fisher_f_nc2_ecf(self):
        '''Returns the Doubly noncentral 𝐹-distribution,
        pdf, cdf and sf, calculated via ecf'''
        return ctxm.fisher_f_nc2_ecf(self)

#  10.1.30 Doubly noncentral 𝐹-distribution: qtf and isf

    def fisher_f_nc2_ecf_inv(self):
        '''Returns the Doubly noncentral 𝐹-distribution,
        qtf and isf, calculated via ecf_inv'''
        return ctxm.fisher_f_nc2_ecf_inv(self)

#    def fisher_f_nc2_moments(self, k, n1, n2, lambda1, lambda2):
#        return ctxm.fisher_f_nc2_moments(self, k, n1, n2, lambda1, lambda2)


# %%% 10.2 Edgeworth and Cornish-Fisher expansions: discrete (“lattice”)
    # distributions

#   10.2.1 The Sheppard correction

    def sheppard_correction(self, kappa, show=False):
        '''Returns the Sheppard correction'''
        return ctxm.sheppard_correction(self, kappa, show)


#   10.2.2 Poisson distribution: pdf, cdf and sf

    def poisson_ecf(self):
        '''Returns the Poisson distribution,
        pmf, cdf and sf, calculated via ecf'''
        return ctxm.poisson_ecf(self)

#   10.2.3 Poisson distribution: qtf and isf

    def poisson_ecf_inv(self):
        '''Returns the Poisson distribution,
        qtf and isf, calculated via ecf_inv'''
        return ctxm.poisson_ecf_inv(self)

#    def poisson_cumulants(self, mu, maxcum):
#        return ctxm.poisson_cumulants(self, mu, maxcum)


#   10.2.4 Binomial distribution: pdf, cdf and sf

    def binomial_ecf(self):
        '''Returns the Binomial distribution,
        pmf, cdf and sf, calculated via ecf'''
        return ctxm.binomial_ecf(self)

#   10.2.5 Binomial distribution: qtf and isf

    def binomial_ecf_inv(self):
        '''Returns the Binomial distribution,
        qtf and isf, calculated via ecf_inv'''
        return ctxm.binomial_ecf_inv(self)

#    def binomial_cumulants(self, n, p, rmax):
#        return ctxm.binomial_cumulants(self, n, p, rmax)


#   10.2.6 Negative binomial distribution: pdf, cdf and sf

    def negbinom_ecf(self):
        '''Returns the Negative binomial distribution,
        pmf, cdf and sf, calculated via ecf'''
        return ctxm.negbinom_ecf(self)

#   10.2.7 Negative binomial distribution: qtf and isf

    def negbinom_ecf_inv(self):
        '''Returns the Negative binomial distribution,
        qtf and isf, calculated via ecf_inv'''
        return ctxm.negbinom_ecf_inv(self)

#    def negbinom_cumulants(self, r, p, jmax):
#        return ctxm.negbinom_cumulants(self, r, p, jmax)


#   10.2.8 Hypergeometric distribution: pdf, cdf and sf

    def hypergeo_ecf(self):
        '''Returns the Hypergeometric distribution,
        pmf, cdf and sf, calculated via ecf'''
        return ctxm.hypergeo_ecf(self)

#   10.2.9 Hypergeometric distribution: qtf and isf

    def hypergeo_ecf_inv(self):
        '''Returns the Hypergeometric distribution,
        qtf and isf, calculated via ecf_inv'''
        return ctxm.hypergeo_ecf_inv(self)

#    def hypergeo_rawmoments(self, M, n, NN, rmax):
#        return ctxm.hypergeo_rawmoments(self, M, n, NN, rmax)
#
#    def hypergeo_cumulants(self, M, n, NN, rmax):
#        return ctxm.hypergeo_cumulants(self, M, n, NN, rmax)


#   10.2.10 Wilcoxon Signed Rank distribution: pdf, cdf and sf

    def wilcoxon_ecf(self, x, N, order):
        '''Returns the Wilcoxon Signed Rank distribution,
        pmf, cdf and sf, calculated via ecf'''
        return ctxm.wilcoxon_ecf(self, x, N, order)

#   10.2.11 Wilcoxon Signed Rank distribution: qtf and isf

    def wilcoxon_ecf_inv(self, L1, R1, N, order):
        '''Returns the Wilcoxon Signed Rank distribution,
        qtf and isf, calculated via ecf_inv'''
        return ctxm.wilcoxon_ecf_inv(self, L1, R1, N, order)

#    def wilcoxon_cumulants(self, n, maxcum):
#        return ctxm.wilcoxon_cumulants(self, n, maxcum)


#   10.2.12 Kendall’s 𝑆 (or 𝜏 ) distribution: pdf, cdf and sf

    def kendall_ecf(self, x, N, order):
        '''Returns Kendall’s 𝑆 (or 𝜏 ) distribution,
        pmf, cdf and sf, calculated via ecf'''
        return ctxm.kendall_ecf(self, x, N, order)

#   10.2.13 Kendall’s 𝑆 (or 𝜏 ) distribution: qtf and isf

    def kendall_ecf_inv(self, L1, R1, N, order):
        '''Returns Kendall’s 𝑆 (or 𝜏 ) distribution,
        qtf and isf, calculated via ecf_inv'''
        return ctxm.kendall_ecf_inv(self, L1, R1, N, order)

#    def kendall_cumulants(self, n, maxcum):
#        return ctxm.kendall_cumulants(self, n, maxcum)


#   10.2.14 Mann-Whitney 𝑈 distribution: pdf, cdf and sf

    def mannwhitney_ecf(self):
        '''Returns Mann-Whitney's 𝑈 distribution,
        pmf, cdf and sf, calculated via ecf'''
        return ctxm.mannwhitney_ecf(self)

#   10.2.15 Mann-Whitney 𝑈 distribution: qtf and isf

    def mannwhitney_ecf_inv(self):
        '''Returns Mann-Whitney's 𝑈 distribution,
        qtf and isf, calculated via ecf_inv'''
        return ctxm.mannwhitney_ecf_inv(self)


#   10.2.16 Jonckheere-Terpsta 𝑆 distribution: pdf, cdf and sf

    def jterpsta_ecf(self):
        '''Returns Jonckheere-Terpsta's 𝑆 distribution,
        pmf, cdf and sf, calculated via ecf'''
        return ctxm.jterpsta_ecf(self)

#   10.2.17 Jonckheere-Terpsta 𝑆 distribution: qtf and isf

    def jterpsta_ecf_inv(self):
        '''Returns Jonckheere-Terpsta's 𝑆 distribution,
        qtf and isf, calculated via ecf_inv'''
        return ctxm.jterpsta_ecf_inv(self)

#    def TerpstaCum(self, k, n, maxcum):
#        return ctxm.TerpstaCum(self, k, n, maxcum)


#   10.2.18 Page 𝐿 distribution: pdf, cdf and sf

    def page_ecf(self):
        '''Returns Page's 𝐿 distribution,
        pmf, cdf and sf, calculated via ecf'''
        return ctxm.page_ecf(self)

#   10.2.19 Page 𝐿 distribution: qtf and isf

    def page_ecf_inv(self):
        '''Returns Page's 𝐿 distribution,
        qtf and isf, calculated via ecf_inv'''
        return ctxm.page_ecf_inv(self)


# %%%  10.3 Luggannini-Rice and Jensen saddle point expansions: continuous
    # distributions

#   10.3.1 Luggannini-Rice expansion: general approximation to the pdf, cdf, and
    # sf

    def lugannani_rice(self, order, kderiv, s, verbose=True):
        '''Returns the Luggannini-Rice expansion: general approximation to the
        pdf, cdf, and sf'''
        return ctxm.lugannani_rice(self, order, kderiv, s, verbose)


#   10.3.2a Jensen expansion: general approximation to the pdf, cdf, and sf

    def jensen(self, kderiv, s):
        '''Returns the Jensen expansion: general approximation to the
        pdf, cdf, and sf'''
        return ctxm.jensen(self, kderiv, s)


#   10.3.2b Inverse Jensen expansion: general approximation to the qtf and isf

    def jensen_inverse(self, n0, lambda0_, za_):
        '''Returns the Inverse Jensen expansion: general approximation to the
        qtf and isf'''
        return ctxm.jensen_inverse(self, n0, lambda0_, za_)


#   10.3.3 Central Chi-square distribution: pdf, cdf, sf

    def chi_squared_spa(self):
        '''Returns the Central Chi-square distribution,
        pdf, cdf and sf, calculated via spa'''
        return ctxm.chi_squared_spa(self)

#   10.3.4 Central Chi-square distribution: qtf, isf

    def chi_squared_spa_inv(self):
        '''Returns the Central Chi-square distribution,
        qtf and isf, calculated via spa_inv'''
        return ctxm.chi_squared_spa_inv(self)


#   10.3.5 Fisher 𝑧 distribution: pdf, cdf, sf

    def fisher_z_spa(self):
        '''Returns the Central Fisher 𝑧 distribution,
        pdf, cdf and sf, calculated via spa'''
        return ctxm.fisher_z_spa(self)

#   10.3.6 Fisher 𝑧 distribution: qtf, isf

    def fisher_z_spa_inv(self):
        '''Returns the Central Fisher 𝑧 distribution,
        qtf and isf, calculated via spa_inv'''
        return ctxm.fisher_z_spa_inv(self)


#   10.3.7 Noncentral Chi-square distribution: pdf, cdf, sf

    def chi2_nc_spa(self, x0, n0, lambda0_, Order=10, verbose=False):
        '''Returns the Noncentral Chi-square distribution,
        pdf, cdf and sf, calculated via spa'''
        return ctxm.chi2_nc_spa(self, x0, n0, lambda0_, Order, verbose)


#   10.3.8 Noncentral Chi-square distribution: qtf, isf

    def chi2_nc_spa_inv(self):
        '''Returns the Noncentral Chi-square distribution,
        qtf and isf, calculated via spa_inv'''
        return ctxm.chi2_nc_spa_inv(self)


#  10.3.9 Doubly Non-central Fisher F distribution

    def fisher_f_nc2_spa(self, x, n1, n2, lambda1, lambda2):
        '''Returns the Doubly Non-central Fisher F distribution,
        pdf, cdf and sf, calculated via spa'''
        return ctxm.fisher_f_nc2_spa(self, x, n1, n2, lambda1, lambda2)


#  10.3.10 Doubly Non-central Fisher F distribution: qtf, isf

    def fisher_f_nc2_spa_inv(self):
        '''Returns the Doubly Non-central Fisher F distribution,
        qtf and isf, calculated via spa_inv'''
        return ctxm.fisher_f_nc2_spa_inv(self)


#  10.3.11 Wilks’ Λ distribution, pdf, cdf, sf

    def wilks_lambda_spa(self):
        '''Returns Wilks’ Λ distribution,
        pdf, cdf and sf, calculated via spa'''
        return ctxm.wilks_lambda_spa(self)

#  10.3.12 Wilks’ Λ distribution, cdf and sf

    def wilks_lambda_spa_inv(self):
        '''Returns Wilks’ Λ distribution,
        qtf and isf, calculated via spa_inv'''
        return ctxm.wilks_lambda_spa_inv(self)


#  10.3.13 Distribution of the product of independent beta variables, pdf, cdf,
    # sf

    def beta_prod_spa(self):
        '''Returns the Distribution of the product of independent beta
        variables, pdf, cdf and sf, calculated via spa'''
        return ctxm.beta_prod_spa(self)

#  10.3.14 Distribution of the product of independent beta variables : qtf, isf

    def beta_prod_spa_inv(self):
        '''Returns the Distribution of the product of independent beta
        variables, qtf and isf, calculated via spa_inv'''
        return ctxm.beta_prod_spa_inv(self)


#  10.3.15 Box distribution: pdf, cdf, sf

    def box_spa(self):
        '''Returns the Box distribution,
        pdf, cdf and sf, calculated via spa'''
        return ctxm.box_spa(self)

#  10.3.16 Box distribution : qtf, isf
    def box_spa_inv(self):
        '''Returns the Box distribution,
        qtf and isf, calculated via spa_inv'''
        return ctxm.box_spa_inv(self)


#  10.3.17 Non-central Beta distribution: pdf, cdf, sf

    def beta_nc_spa(self):
        '''Returns the Non-central Beta distribution,
        pdf, cdf and sf, calculated via spa'''
        return ctxm.beta_nc_spa(self)

#  10.3.18 Non-central Beta distribution : qtf, isf

    def beta_nc_spa_inv(self):
        '''Returns the Non-central Beta distribution,
        qtf and isf, calculated via spa_inv'''
        return ctxm.beta_nc_spa_inv(self)


#  10.3.19 Fisher’s 𝑅2 distribution: pdf, cdf, sf

    def fisher_r2_spa(self):
        '''Returns Fisher’s 𝑅2 distribution,
        pdf, cdf and sf, calculated via spa'''
        return ctxm.fisher_r2_spa(self)

#  10.3.20 Fisher’s 𝑅2 distribution : qtf, isf

    def fisher_r2_spa_inv(self):
        '''Returns Fisher’s 𝑅2 distribution,
        qtf and isf, calculated via spa_inv'''
        return ctxm.fisher_r2_spa_inv(self)


#  10.3.21 Noncentral Wilks’ Λ distribution: MANOVA, pdf, cdf, sf

    def wilks_lambda_glm_spa(self):
        '''Returns the Noncentral Wilks’ Λ distribution: MANOVA,
        pdf, cdf and sf, calculated via spa'''
        return ctxm.wilks_lambda_glm_spa(self)

#  10.3.22 Noncentral Wilks’ Λ distribution: MANOVA, qtf, isf

    def wilks_lambda_glm_inv(self):
        '''Returns the Noncentral Wilks’ Λ distribution: MANOVA,
        qtf and isf, calculated via spa_inv'''
        return ctxm.wilks_lambda_glm_inv(self)


#  10.3.23 Noncentral Wilks’ Λ distribution: Independence, pdf, cdf, sf

    def wilks_lambda_ind_spa(self):
        '''Returns the Noncentral Wilks’ Λ distribution: Independence,
        pdf, cdf and sf, calculated via spa'''
        return ctxm.wilks_lambda_ind_spa(self)

#  10.3.24 Noncentral Wilks’ Λ distribution: Independence, : qtf, isf

    def wilks_lambda_ind_spa_inv(self):
        '''Returns the Noncentral Wilks’ Λ distribution: Independence,
        qtf and isf, calculated via spa_inv'''
        return ctxm.wilks_lambda_ind_spa_inv(self)


# %%% 10.4 Luggannini-Rice and Jensen saddle point expansions: discrete
    # (“lattice”) distributions


#  10.4.1 The Sheppard correction

    def sheppard_per_cgf(self):
        '''Returns the Sheppard correction for the CGF'''
        return ctxm.sheppard_per_cgf(self)


#  10.4.2 Poisson distribution: pdf, cdf, sf

    def poisson_spa(self):
        '''Returns the Poisson distribution,
        pdf, cdf and sf, calculated via spa'''
        return ctxm.poisson_spa(self)

#  10.4.3 Poisson distribution: qtf, isf

    def poisson_spa_inv(self):
        '''Returns the Poisson distribution,
        qtf and isf, calculated via spa_inv'''
        return ctxm.poisson_spa_inv(self)


#  10.4.4 Binomial distribution: pdf, cdf and sf

    def binomial_spa(self):
        '''Returns the Binomial distribution,
        pdf, cdf and sf, calculated via spa'''
        return ctxm.binomial_spa(self)

#  10.4.5 Binomial distribution: qtf and isf

    def binomial_spa_inv(self):
        '''Returns the Binomial distribution,
        qtf and isf, calculated via spa_inv'''
        return ctxm.binomial_spa_inv(self)

    def binomial_kderiv(self, order, t, n, p):
        '''Returns the derivatives of the CGF of Binomial distribution'''
        return ctxm.binomial_kderiv(self, order, t, n, p)


#  10.4.6 Negative binomial distribution: pdf, cdf and sf

    def negbinom_spa(self):
        '''Returns the Negative binomial distribution,
        pdf, cdf and sf, calculated via spa'''
        return ctxm.negbinom_spa(self)

#  10.4.7 Negative binomial distribution: qtf and isf

    def negbinom_spa_inv(self):
        '''Returns the Negative binomial distribution,
        qtf and isf, calculated via spa_inv'''
        return ctxm.negbinom_spa_inv(self)

    def negbinomial_kderiv(self, order, t, r, p):
        '''Returns the derivatives of the CGF of the Binomial distribution'''
        return ctxm.negbinomial_kderiv(self, order, t, r, p)


#  10.4.8 Hypergeometric distribution: pdf, cdf and sf

    def hypergeo_spa(self):
        '''Returns the Hypergeometric distribution,
        pdf, cdf and sf, calculated via spa'''
        return ctxm.hypergeo_spa(self)

#  10.4.9 Hypergeometric distribution: qtf and isf

    def hypergeo_spa_inv(self):
        '''Returns the Hypergeometric distribution,
        qtf and isf, calculated via spa_inv'''
        return ctxm.hypergeo_spa_inv(self)

    def hypergeo_kderiv(self, t, n, K, N):
        '''Returns the derivatives of the CGF of the Hypergeometric
        distribution'''
        return ctxm.hypergeo_kderiv(self, t, n, K, N)


#  10.4.10 Wilcoxon distribution: pdf, cdf, sf

    def wilcoxon_spa(self):
        '''Returns the Wilcoxon distribution,
        pdf, cdf and sf, calculated via spa'''
        return ctxm.wilcoxon_spa(self)

#  10.4.11 Wilcoxon distribution: qtf, isf

    def wilcoxon_spa_inv(self):
        '''Returns the Wilcoxon distribution,
        qtf and isf, calculated via spa_inv'''
        return ctxm.wilcoxon_spa_inv(self)


#  10.4.12 Mann-Whitney’s U distribution: pdf, cdf, sf

    def mannwhitney_spa(self):
        '''Returns the Mann-Whitney’s U distribution,
        pdf, cdf and sf, calculated via spa'''
        return ctxm.mannwhitney_spa(self)

#  10.4.13 Mann-Whitney’s U distribution: qtf, isf

    def mannwhitney_spa_inv(self):
        '''Returns the Mann-Whitney’s U distribution,
        qtf and isf, calculated via spa_inv'''
        return ctxm.mannwhitney_spa_inv(self)


#  10.4.14 Kendall’s Tau distribution: pdf, cdf, sf

    def kendall_tau_spa(self):
        '''Returns Kendall’s Tau distribution,
        pdf, cdf and sf, calculated via spa'''
        return ctxm.kendall_tau_spa(self)

#  10.4.15 Kendall’s Tau distribution: qtf, isf

    def kendall_tau_spa_inv(self):
        '''Returns Kendall’s Tau distribution,
        qtf and isf, calculated via spa_inv'''
        return ctxm.kendall_tau_spa_inv(self)


#  10.4.16 Jonckheere-Terpsta 𝑆 distribution: pdf, cdf, sf

    def jterpsta_spa(self):
        '''Returns the Jonckheere-Terpsta 𝑆 distribution,
        pdf, cdf and sf, calculated via spa'''
        return ctxm.jterpsta_spa(self)

#  10.4.17 Jonckheere-Terpsta 𝑆 distribution: qtf, isf

    def jterpsta_spa_inv(self):
        '''Returns the Jonckheere-Terpsta 𝑆 distribution,
        qtf and isf, calculated via spa_inv'''
        return ctxm.jterpsta_spa_inv(self)


#  10.4.18 Page 𝐿 distribution: pdf, cdf, sf

    def page_spa(self):
        '''Returns the Page 𝐿 distribution,
        pdf, cdf and sf, calculated via spa'''
        return ctxm.page_spa(self)

#  10.4.19 Page 𝐿 distribution: qtf, isf

    def page_spa_inv(self):
        '''Returns the Page 𝐿 distribution,
        qtf and isf, calculated via spa_inv'''
        return ctxm.page_spa_inv(self)


# %%%  10.5 Box-Davis expansions and their inverses

#  10.5.1 Box-Davis expansion: general approximation to the pdf, cdf and sf

    def box_davis_expansion(self, x, f, rho, omega):
        '''Returns the Box-Davis expansion: a general approximation to the
        pdf, cdf and sf'''
        return ctxm.box_davis_expansion(self, x, f, rho, omega)

#  10.5.2 Inverse Box-Davis expansion: a general approximation to the qtf and
    # isf

    def box_davis_expansion_inv(self, q, f, rho, omega):
        '''Returns the Inverse Box-Davis expansion: a general approximation
        to the pdf, cdf and sf'''
        return ctxm.box_davis_expansion_inv(self, q, f, rho, omega)


#  10.5.3 Wilks’ Lambda distribution: pdf, cdf and sf

    def wilks_lambda_bd(self, x, f, rho, omega):
        '''Returns Wilks’ Lambda distribution,
        pdf, cdf and sf, calculated via Box-Davis expansion'''
        return ctxm.wilks_lambda_bd(self, x, f, rho, omega)

#  10.5.4 Wilks’ Lambda distribution: qtf and isf

    def wilks_lambda_bd_inv(self, q, f, rho, omega):
        '''Returns Wilks’ Lambda distribution,
        qtf and isf, calculated via Inverse Box-Davis expansion'''
        return ctxm.wilks_lambda_bd_inv(self, q, f, rho, omega)


#  10.5.5 Distribution of the product of independent beta variates: pdf, cdf
    # and sf

    def beta_product_bd(self, x, f, rho, omega):
        '''Returns the Distribution of the product of independent beta
        pdf, cdf and sf, calculated via Box-Davis expansion'''
        return ctxm.beta_product_bd(self, x, f, rho, omega)

# 10.5.6 Distribution of the product of independent beta variates: qtf and isf

    def beta_product_bd_inv(self, q, f, rho, omega):
        '''Returns the Distribution of the product of independent beta
        variates, qtf and isf, calculated via Inverse Box-Davis expansion'''
        return ctxm.beta_product_bd_inv(self, q, f, rho, omega)


#  10.5.7 Distribution of Box’s test of equality of k covariance matrices,
    # unequal sample sizes: pdf, cdf and sf

    def box_cov_bd(self, x, f, rho, omega):
        '''Returns the Distribution of Box’s test of equality of k covariance
        matrices, unequal sample sizes:
        pdf, cdf and sf, calculated via Box-Davis expansion'''
        return ctxm.box_cov_bd(self, x, f, rho, omega)

#  10.5.8 Distribution of Box’s test of equality of k covariance matrices,
    # unequal sample sizes: qtf and isf

    def box_cov_bd_inv(self, q, f, rho, omega):
        '''Returns the Distribution of Box’s test of equality of k covariance
        matrices, unequal sample sizes:
        qtf and isf, calculated via Inverse Box-Davis expansion'''
        return ctxm.box_cov_bd_inv(self, q, f, rho, omega)


#  10.5.9 Distribution of Box’s test for same multivariate normal
    # distributions, unequal sample sizes: pdf, cdf and sf

    def box_means_cov_bd(self, x, f, rho, omega):
        '''Returns the Distribution of Box’s test for same multivariate normal
        distributions, unequal sample sizes:
        pdf, cdf and sf, calculated via Box-Davis expansion'''
        return ctxm.box_means_cov_bd(self, x, f, rho, omega)

#  10.5.10 Distribution of Box’s test for same multivariate normal
    # distributions, unequal sample sizes: qtf and isf

    def box_means_cov_bd_inv(self, q, f, rho, omega):
        '''Returns the Distribution of Box’s test for same multivariate normal
        distributions, unequal sample sizes:
        qtf and isf, calculated via Inverse Box-Davis expansion'''
        return ctxm.box_means_cov_bd_inv(self, q, f, rho, omega)


#  10.5.11 Distribution of the modified likelihood ratio test (LRT) for a given
    # covariance matrix: pdf, cdf and sf

    def lrt_vc0_bd(self, x, f, rho, omega):
        '''Returns the Distribution of the modified likelihood ratio test (LRT)
        for a given covariance matrix:
        pdf, cdf and sf, calculated via Box-Davis expansion'''
        return ctxm.lrt_vc0_bd(self, x, f, rho, omega)

#  10.5.12 Distribution of the modified likelihood ratio test (LRT) for a given
    # covariance matrix: qtf and isf

    def lrt_vc0_bd_inv(self, q, f, rho, omega):
        '''Returns the Distribution of the modified likelihood ratio test (LRT)
        for a given covariance matrix:
        qtf and isf, calculated via Inverse Box-Davis expansion'''
        return ctxm.lrt_vc0_bd_inv(self, q, f, rho, omega)


#  10.5.13 Distribution of the modified likelihood ratio test (LRT) for a given
    # covariance matrix and mean: pdf, cdf and sf

    def lrt_x0_vc0_bd(self, x, f, rho, omega):
        '''Returns the Distribution of the modified likelihood ratio test (LRT)
        for a given covariance matrix and mean:
        pdf, cdf and sf, calculated via Box-Davis expansion'''
        return ctxm.lrt_x0_vc0_bd(self, x, f, rho, omega)

#  10.5.14 Distribution of the modified likelihood ratio test (LRT) for a given
    # covariance matrix and mean: qtf and isf

    def lrt_x0_vc0_bd_inv(self, q, f, rho, omega):
        '''Returns the Distribution of the modified likelihood ratio test (LRT)
        for a given covariance matrix and mean:
        qtf and isf, calculated via Inverse Box-Davis expansion'''
        return ctxm.lrt_x0_vc0_bd_inv(self, q, f, rho, omega)


#  10.5.15 Pillai’s 𝑉 distribution: pdf, cdf and sf

    def pillai_v_bd(self, x, f, rho, omega):
        '''Returns Pillai’s 𝑉 distribution:
        pdf, cdf and sf, calculated via Box-Davis expansion'''
        return ctxm.pillai_v_bd(self, x, f, rho, omega)

#  10.5.16 Pillai’s 𝑉 distribution: qtf and isf

    def pillai_v_bd_inv(self, q, f, rho, omega):
        '''Returns Pillai’s 𝑉 distribution:
        qtf and isf, calculated via Inverse Box-Davis expansion'''
        return ctxm.pillai_v_bd_inv(self, q, f, rho, omega)


#  10.5.17 Hotelling’s 𝑇2 distribution: pdf, cdf and sf

    def hotelling_t2_bd(self, x, f, rho, omega):
        '''Returns Hotelling’s 𝑇2 distribution:
        pdf, cdf and sf, calculated via Box-Davis expansion'''
        return ctxm.hotelling_t2_bd(self, x, f, rho, omega)

#  10.5.18 Hotelling’s 𝑇2 distribution: qtf and isf

    def hotelling_t2_bd_inv(self, q, f, rho, omega):
        '''Returns Hotelling’s 𝑇2 distribution:
        qtf and isf, calculated via Inverse Box-Davis expansion'''
        return ctxm.hotelling_t2_bd_inv(self, q, f, rho, omega)


# %% 111 Fast approximations, without error estimates

# %%%  11.1 Approximations based on the normal distribution

# 11.1.1 Non-central chi-squared distribution: cdf and sf (Penev)

    def chi2_nc_penev_cdf(self, x, nu, nc):
        '''Returns the Non-central chi-squared distribution:
        cdf and sf (Penev)'''
        return ctxm.cdisn_penev(self, x, nu, nc)


# 11.1.2 (Non-central) chi-squared distribution: qtf and isf (Canal)

    def chi2_nc_canal_qtf(self, L, R, n):
        '''Returns the (Non-central) chi-squared distribution:
        qtf and isf (Canal)'''
        return ctxm.cdisx_approx(self, L, R, n)


# 11.1.3 Gamma distribution: qtf and isf (Canal)

    def gamma_canal_qtf(self, L, R, a):
        '''Returns the Gamma distribution: qtf and isf (Canal)'''
        return ctxm.gammainv_approx(self, L, R, a)


# 11.1.4 F distribution: qtf and isf (Davis)

    def fisher_f_davis_qtf(self, l, r, m, n):
        '''Returns the F distribution: qtf and isf (Davis)'''
        return ctxm.fdisx_approx(self, l, r, m, n)


# 11.1.5 Beta distribution: qtf and isf (Davis)

    def beta_davis_qtf(self, l, r, a, b):
        '''Returns the Beta distribution: qtf and isf (Davis)'''
        return ctxm.fdisx_approx(self, l, r, a, b)


# 11.1.6 Pearson’s rho distribution: pdf (Winterbottom)

    def pearson_rho_wb_pdf(self, N, r, rho):
        '''Returns Pearson’s rho distribution: pdf (Winterbottom)'''
        return ctxm.pearson_rho_wb_pdf(self)


# 11.1.7 Pearson’s rho distribution: cdf and sf (Winterbottom)

    def pearson_rho_wb_cdf(self, N, r, rho):
        '''Returns Pearson’s rho distribution: cdf and sf (Winterbottom)'''
        return ctxm.pearson_rho_wb_cdf(self, N, r, rho)


# 11.1.8 Pearson’s rho distribution: qtf and isf (Winterbottom)

    def pearson_rho_wb_qtf(self, l, r, n, rho):
        '''Returns Pearson’s rho distribution: qtf and isf (Winterbottom)'''
        return ctxm.pearson_rho_wb_qtf(self, l, r, n, rho)


# 11.1.9 Pearson’s rho distribution: confidence limit for 𝜌 (Winterbottom)

    def pearson_rho_wb_cl(self, l, r, N, x):
        '''Returns Pearson’s rho distribution:
        confidence limit for 𝜌 (Winterbottom)'''
        return ctxm.Rhodisx_W(self, l, r, N, x)


# 11.1.10 Singly noncentral t distribution: pdf (Broda)

    def student_t_nc_broda_pdf(self, x, n, delta):
        '''Returns Pearson’s rho distribution: qtf and isf (Winterbottom)'''
        return ctxm.student_t_nc_broda_pdf(self, x, n, delta)


# 11.1.11 Singly noncentral t distribution: cdf, sf (Broda)

    def student_t_nc_broda_cdf(self, x, n, delta):
        '''Returns the singly noncentral t distribution: cdf, sf (Broda)'''
        return ctxm.student_t_nc_broda_cdf(self, x, n, delta)


# 11.1.12 Singly noncentral t distribution: qtf, isf (Harley)

    def student_t_nc_harley_qtf(self, alpha, df, delta):
        '''Returns the singly noncentral t distribution: qtf, isf (Harley)'''
        return ctxm.student_t_nc_harley_qtf(self, alpha, df, delta)


# 11.1.13 Singly noncentral t distribution: confidence limit for 𝛿 (Akahira)

    def student_t_nc_akahira_cl(self, IsGLM, Df2, t, beta):
        '''Returns the singly noncentral t distribution:
        confidence limit for 𝛿 (Akahira)'''
        return ctxm.student_t_nc_akahira_cl(self, IsGLM, Df2, t, beta)


# 11.1.14 Doubly noncentral t distribution: cdf, sf (Broda)

    def student_t_nc2_broda_cdf(self, alpha, n, delta, theta):
        '''Returns the doubly noncentral t distribution: cdf, sf (Broda)'''
        return ctxm.student_t_nc2_broda_cdf(self, alpha, n, delta, theta)


# 11.1.15 Doubly noncentral t distribution: qtf, isf (Broda)

    def student_t_nc2_broda_qtf(self, x, n, delta, theta):
        '''Returns the doubly noncentral t distribution: qtf, isf (Broda)'''
        return ctxm.student_t_nc2_broda_qtf(self, x, n, delta, theta)


# 11.1.16 Spearman’s rho distribution, first 8 cumulants

    def spearman_mu8(self, x, n, lambda1):
        '''Returns Spearman’s rho distribution, first 8 cumulants'''
        return ctxm.spearman_mu8(self, x, n, lambda1)


# 11.1.17 Mann-Whitney U distribution: general alternatives specified by rank
    # order probabilities, first 4 moments

    def mannwhitney_nc_mu4(self, x, n, lambda1):
        '''Returns Mann-Whitney U distribution: general alternatives specified
        by rank order probabilities, first 4 moments'''
        return ctxm.mannwhitney_nc_mu4(self, x, n, lambda1)


# 11.1.18 First 4 moments of Kendalls 𝜏 in the general case

    def kendall_tau_nc_mu4(self, x, n, lambda1):
        '''Returns the First 4 moments of Kendalls 𝜏 in the general case'''
        return ctxm.kendall_tau_nc_mu4(self, x, n, lambda1)


# %%%  11.2 Approximations based on the chi-squared distribution


# 11.2.1 Non-Central chi-squared distribution: cdf, sf (Patnaik)

    def chi_squared_nc_mu2_cdf(self, x, n, lambda1):
        '''Returns the Non-Central chi-squared distribution:
        cdf, sf (Patnaik)'''
        return ctxm.chi_squared_nc_mu2_cdf(self, x, n, lambda1)


# 11.2.2 Non-Central chi-squared distribution: qtf, isf (Patnaik)

    def chi_squared_nc_mu2_qtf(self, n, lambda1, LeftTail, RightTail):
        '''Returns the Non-Central chi-squared distribution:
        qtf, isf (Patnaik)'''
        return ctxm.chi_squared_nc_mu2_qtf(self, n, lambda1, LeftTail,
                                           RightTail)


# 11.2.3 Non-Central chi-squared distribution:
    # confidence limit for 𝜆 (Winterbottom)

    def chi_squared_nc_wb_cl(self, F, alpha, Beta):
        '''Returns the Non-Central chi-squared distribution:
        confidence limit for 𝜆 (Winterbottom)'''
        return ctxm.chi_squared_nc_wb_cl(self, F, alpha, Beta)


# 11.2.4 Roy’s largest root 𝜃 distribution: pdf (Chiani)

    def roy_chiani_pdf(self, t1, p, n1, n2):
        '''Returns Roy’s largest root 𝜃 distribution: pdf (Chiani)'''
        return ctxm.roy_chiani_pdf(self, t1, p, n1, n2)


# 11.2.5 Roy’s largest root distribution: cdf and sf (Chiani)

    def roy_chiani_cdf(self, t1, p, n1, n2):
        '''Returns Roy’s largest root distribution: cdf and sf (Chiani)'''
        return ctxm.roy_chiani_cdf(self, t1, p, n1, n2)


# 11.2.6 Roy’s largest root distribution: qtf and isf (Chiani)

    def roy_chiani_qtf(self, LeftTail, p, n1, n2):
        '''Returns Roy’s largest root distribution: qtf and isf (Chiani)'''
        return ctxm.roy_chiani_qtf(self, LeftTail, p, n1, n2)


# %%%  11.3 Approximations based on the central F or beta distribution

# 11.3.1 Dunn-Šidák percentage points

    def dunn_sidak_qtf(self, LeftTail, RightTail, f1):
        '''Returns Dunn-Šidák percentage points'''
        return ctxm.dunn_sidak_qtf(self, LeftTail, RightTail, f1)


# 11.3.2 Singly non-central Fisher F distribution: cdf, sf (Patnaik)

    def fisher_f_nc_mu2_cdf(self, X, f1, f2, L=0, IsGLM=True):
        '''Returns the singly non-central Fisher F distribution:
        cdf, sf (Patnaik)'''
        return ctxm.fisher_f_nc_mu2_cdf(self, X, f1, f2, L, IsGLM)


# 11.3.3 Singly non-central F distribution: qtf, isf (Patnaik)

    def fisher_f_nc_mu2_qtf(self, LeftTail, f1, f2, L=0, IsGLM=True):
        '''Returns the singly non-central Fisher F distribution:
        qtf, isf (Patnaik)'''
        return ctxm.fisher_f_nc_mu2_qtf(self, LeftTail, f1, f2, L, IsGLM)


# 11.3.4 Singly non-central F: confidence interval for the noncentrality
    # parameter 𝜆

    def fisher_f_nc_cl_(self, f1, f2,  X, l1, l2, LeftTail, RightTail):
        '''Returns the singly non-central Fisher F distribution:
        confidence interval for the noncentrality parameter 𝜆'''
        return ctxm.fisher_f_nc_cl_(self, f1, f2,  X, l1, l2, LeftTail,
                                    RightTail)


# 11.3.5 Doubly non-central F distribution: cdf, sf (Patnaik)

    def fisher_f_nc2_mu2_cdf(self, X, f1, f2,  l1, l2):
        '''Returns the doubly non-central Fisher F distribution:
        cdf, sf (Patnaik)'''
        return ctxm.fisher_f_nc2_mu2_cdf(self, X, f1, f2,  l1, l2)


# 11.3.6 Doubly non-central F distribution: qtf, isf (Patnaik)

    def fisher_f_nc2_mu2_qtf(self, LeftTail, f1, f2, l1, l2):
        '''Returns the doubly non-central Fisher F distribution:
        qtf, isf (Patnaik)'''
        return ctxm.fisher_f_nc2_mu2_qtf(self, LeftTail, f1, f2, l1, l2)


# 11.3.7 Fisher 𝑅2 distribution: cdf, sf (Lee and Gurland)

    def fisher_r2_lee_cdf(self, r2, p, N, Rho2):
        '''Returns the Fisher 𝑅2 distribution: cdf, sf (Lee and Gurland)'''
        return ctxm.fisher_r2_lee_cdf(self, r2, p, N, Rho2)


# 11.3.8 Fisher 𝑅2 distribution: qtf, isf (Lee and Gurland)

    def fisher_r2_lee_qtf(self, L, p, N, rho2):
        '''Returns the Fisher 𝑅2 distribution: qtf, isf (Lee and Gurland)'''
        return ctxm.fisher_r2_lee_qtf(self, L, p, N, rho2)


# 11.3.9 Fisher 𝑅2 distribution: confidence limit for rho^2

    def fisher_r2_lee_cl(self, alpha, beta, p, N):
        '''Returns the Fisher 𝑅2 distribution: confidence limit for rho^2'''
        return ctxm.fisher_r2_lee_cl(self, alpha, beta, p, N)


# 11.3.10 Central Wilks’ Lambda distribution: cdf, sf (Rao)

    def wilks_lambda_rao_cdf(self, x, p, f1, f2):
        '''Returns Central Wilks’ Lambda: cdf, sf (Rao)'''
        return ctxm.wilks_lambda_rao_cdf(self, x, p, f1, f2)

    def wilks_lambda_bp_cdf(self, x, p, f1, f2):
        '''Returns Central Wilks’ Lambda: cdf, sf (Box-Davis cdf)'''
        return ctxm.wilks_lambda_bp_cdf(self, x, p, f1, f2)

    def wilks_lambda_bp_pdf(self, x, p, f1, f2):
        '''Returns Central Wilks’ Lambda: cdf, sf (Box-Davis pdf)'''
        return ctxm.wilks_lambda_bp_pdf(self, x, p, f1, f2)


# 11.3.11 Central Wilks’ Lambda distribution: qtf, isf (Rao)

    def wilks_lambda_rao_qtf(self, LeftTail, Righttail, p, f1, f2):
        '''Returns Central Wilks’ Lambda: cdf, sf (Box-Davis pdf)'''
        return ctxm.wilks_lambda_rao_qtf(self, LeftTail, Righttail, p, f1, f2)

    def wilks_lambda_bp_qtf(self, LeftTail, Righttail, p, f1, f2):
        '''Returns Central Wilks’ Lambda: qtf (Box-Davis pdf)'''
        return ctxm.wilks_lambda_bp_qtf(self, LeftTail, Righttail, p, f1, f2)


# 11.3.12 Central Hotelling’s 𝑇2 distribution: cdf, sf (Pillai and Young)

    def hotelling_t2_mu3_cdf(self, p, m, n, x):
        '''Returns the Central Hotelling’s 𝑇2 distribution:
        cdf, sf (Pillai and Young)'''
        return ctxm.hotelling_t2_mu3_cdf(self, p, m, n, x)


# 11.3.13 Central Hotelling’s 𝑇2 distribution: qtf, isf (Pillai and Young)

    def hotelling_t2_mu3_qtf(self, p, m, n, LeftTail, Righttail):
        '''Returns the Central Hotelling’s 𝑇2 distribution:
        qtf, isf (Pillai and Young)'''
        return ctxm.hotelling_t2_mu3_qtf(self, p, m, n, LeftTail, Righttail)


# 11.3.14 Central Pillai’s 𝑉 distribution: cdf, sf (Ginzberg)

    def pillai_v_mu3_cdf(self, p, N1, n2, x):
        '''Returns the Central Pillai’s 𝑉 distribution:
        cdf, sf (Ginzberg)'''
        return ctxm.pillai_v_mu3_cdf(self, p, N1, n2, x)


# 11.3.15 Central Pillai’s 𝑉 distribution: qtf, isf (Ginzberg)

    def pillai_v_mu3_qtf(self, p, n1, n2, LeftTail, Righttail):
        '''Returns the Central Pillai’s 𝑉 distribution:
        qtf, isf (Ginzberg)'''
        return ctxm.pillai_v_mu3_qtf(self, p, n1, n2, LeftTail, Righttail)


# 11.3.16 Product of independent beta variables: cdf, sf (Nagarsenker)

    def beta_product_mu3_pdf(self, x, p, b, c):
        '''Returns the distribution of the Product of independent beta
        variables: pdf (Nagarsenker)'''
        return ctxm.beta_product_mu3_pdf(self, x, p, b, c)

    def beta_product_mu3_cdf(self, x, p, b, c):
        '''Returns the distribution of the Product of independent beta
        variables: cdf, sf (Nagarsenker)'''
        return ctxm.beta_product_mu3_cdf(self, x, p, b, c)


# 11.3.17 Product of independent beta variables: qtf, isf (Nagarsenker)

    def beta_product_mu3_qtf(self, LeftTail, RightTail, p, b, c):
        '''Returns the distribution of the Product of independent beta
        variables: cdf, sf (Nagarsenker)'''
        return ctxm.beta_product_mu3_qtf(self,  LeftTail, RightTail, p, b, c)


# %%%  11.4 Approximations based on the noncentral chi-squared distribution


# 11.4.1 Non-central Wilks’ Lambda (GLM): cdf and sf (Fujikoshi)

    def wilks_lambda_glm_chi2_cdf(self, p, q, n, x, omega):
        '''Returns the distribution of Non-central Wilks’ Lambda (GLM):
        cdf and sf (Fujikoshi)'''
        return ctxm.wilks_lambda_glm_chi2_cdf(self, p, q, n, x, omega)


# 11.4.2 Non-central Wilks’ Lambda (independence): cdf and sf (Lee)

    def wilks_lambda_ind_chi2_cdf(self, p, q, n, x, omega):
        '''Returns the distribution of Non-central Wilks’ Lambda
        (independence): cdf and sf (Lee)'''
        return ctxm.wilks_lambda_ind_chi2_cdf(self, p, q, n, x, omega)


# 11.4.3 Non-central Pillai’s V (GLM): cdf and sf Fujikoshi

    def pillai_v_glm_chi2_cdf(self, p, q, n, x, omega):
        '''Returns the distribution of Pillai’s V (GLM):
        cdf and sf (Fujikoshi)'''
        return ctxm.pillai_v_glm_chi2_cdf(self, p, q, n, x, omega)


# 11.4.4 Non-central Pillai’s V (independence): cdf and sf (Lee)

    def pillai_v_ind_chi2_cdf(self, p, q, n, x, omega):
        '''Returns the distribution of Pillai’s V (independence):
        cdf and sf (Lee)'''
        return ctxm.pillai_v_ind_chi2_cdf(self, p, q, n, x, omega)


# 11.4.5 Non-central Hotelling'S 𝑇2 (GLM): cdf and sf (Fujikoshi)

    def hotelling_t2_glm_chi2_cdf(self, p, q, n, x, omega):
        '''Returns the distribution of Hotelling's 𝑇2 (GLM):
        cdf and sf (Fujikoshi)'''
        return ctxm.hotelling_t2_glm_chi2_cdf(self, p, q, n, x, omega)


# 11.4.6 Non-central Hotelling's 𝑇2 (independence): cdf and sf (Lee)

    def hotelling_t2_ind_chi2_cdf(self, p, q, n, x, omega):
        '''Returns the distribution of Hotelling's 𝑇2 (independence):
        cdf and sf (Lee)'''
        return ctxm.hotelling_t2_ind_chi2_cdf(self, p, q, n, x, omega)


# %%%  11.5 Approximations based on the noncentral F or beta distribution


# 11.5.1 Multiple correlation coefficient (Lee and Gurland)

    def fisher_r2_lee_mu3_cdf(self, r2, f1, f2, Rho2):
        '''Returns the distribution of Multiple correlation coefficient
        (Lee and Gurland)'''
        return ctxm.fisher_r2_lee_mu3_cdf(self, r2, f1, f2, Rho2)


# 11.5.2 Noncentral Wilks’ Lambda under the GLM or independence alternative

    def wilks_lambda_glm_mu2_cdf(self, p, q, n, x, omega):
        '''Returns the distribution of Noncentral Wilks’ Lambda under the GLM
        or independence alternative'''
        return ctxm.wilks_lambda_glm_mu2_cdf(self, p, q, n, x, omega)

    def wilks_lambda_ind_mu2_cdf(self, p, q, n, x, omega):
        '''Returns the distribution of Noncentral Wilks’ Lambda under the GLM
        or independence alternative'''
        return ctxm.wilks_lambda_ind_mu2_cdf(self, p, q, n, x, omega)


# 11.5.4 Noncentral Pillai’s V under the GLM or independence alternative

    def pillai_v_glm_mu2_cdf(self, p, q, n, x, omega):
        '''Returns the distribution of Noncentral Pillai’s V under the GLM
        or independence alternative'''
        return ctxm.pillai_v_glm_mu2_cdf(self, p, q, n, x, omega)

    def pillai_v_ind_mu2_cdf(self, p, q, n, x, omega):
        '''Returns the distribution of Noncentral Pillai’s V under the GLM
        or independence alternative'''
        return ctxm.pillai_v_ind_mu2_cdf(self, p, q, n, x, omega)


# 11.5.3 Noncentral Hotelling’s T under the GLM or independence alternative

    def hotelling_t2_glm_mu2_cdf(self, p, q, n, x, omega):
        '''Returns the distribution of Noncentral Hotelling’s T under the GLM
        or independence alternative'''
        return ctxm.hotelling_t2_glm_mu2_cdf(self, p, q, n, x, omega)

    def hotelling_t2_ind_mu2_cdf(self, p, q, n, x, omega):
        '''Returns the distribution of Noncentral Hotelling’s T under the GLM
        or independence alternative'''
        return ctxm.hotelling_t2_ind_mu2_cdf(self, p, q, n, x, omega)


# 11.5.5 Noncentral Roy’s largest root under the GLM or independence
    # alternative

    def roy_glm_mu2_cdf(self, ctx, IsRho, Model, p, m, n, x, omega):
        '''Returns the distribution of Noncentral Roy’s largest root under
        the GLM or independence alternative'''
        return ctxm.roy_glm_mu2_cdf(self, IsRho, Model, p, m, n, x, omega)


# %%% 11.6 Approximations based on hypergeometric functions of scalar argument


# 11.6.1 Hypergeometric function 1𝐹1 for matrix argument
    # (Butler’s approximation)

    def hypergeom_matrix_1f1_butler(self, r2, f1, f2, Rho2):
        '''Returns the Hypergeometric function 1𝐹1 for matrix argument
        (Butler’s approximation)'''
        return ctxm.hypergeom_matrix_1f1_butler(self, r2, f1, f2, Rho2)


# 11.6.3 Hypergeometric function 2𝐹1 for matrix argument
    # (Butler’s approximation)

    def hypergeom_matrix_2f1_butler(self, a, b, c, x):
        '''Returns the Hypergeometric function 2𝐹1 for matrix argument
        (Butler’s approximation)'''
        return ctxm.hypergeom_matrix_2f1_butler(self, a, b, c, x)

