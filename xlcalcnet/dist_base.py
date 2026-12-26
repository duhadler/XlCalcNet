# -*- coding: utf-8 -*-
"""
@author: DH
"""


# %% 16 Base class for random variables with univariate distributions


class ctx_rv_base(object):
    r"""
    Basic text for a univariate distribution
    """

    __ctx = None

    __supportleft = None
    __supportright = None

    __rangeleft = None
    __rangeright = None

    __x = None
    __q = None

    __onemx = None
    __onemq = None

    __pdf_method = "auto"
    __cdf_method = "auto"

    def __init__(self):
        pass

    @property
    def ctx(self):
        return self.__ctx

    def support_lower_endpoint(self):
        return self.__supportleft

    def support_upper_endpoint(self):
        return self.__supportright

    def range_lower_endpoint(self):
        return self.__rangeleft


    def range_upper_endpoint(self):
        return self.__rangeright


    def support(self):
        r"""
        Returns the support domain of the distribution function as a tuple.
        """
        return self.__supportleft, self.__supportright


    def range(self):
        r"""
        Returns the range of the distribution function as a tuple.
        """
        return self.__rangeleft, self.__rangeright



    def x(self):
        return self.__x

    def onemx(self):
        return self.__onemx


    def q(self):
        return self.__q

    def onemq(self):
        return self.__onemq


    def pdf_method(self):
        return self.__pdf_method

    def cdf_method(self):
        return self.__cdf_method

    def set_supportleft(self, sleft):
        self.__supportleft = sleft

    def set_supportright(self, sright):
        self.__supportright = sright

    def set_rangeleft(self, rleft):
        self.__rangeleft = rleft

    def set_rangeright(self, rright):
        self.__rangeright = rright



    def set_x(self, x):
        self.__x = x

    def set_ctx(self, ctx_):
        self.__ctx = ctx_

    def set_pdf_method(self, method='default'):
        r"""
        Sets the algorithm used for the calculation of the pdf. The default is "auto",
        which will select the algorithm automatically. Choices which are always available are

        :"default": An automatic choice of algorithm.

        :"diff_cdf": Numerical differentiation of the cdf is used.

        :"fft": Numerical integration of the characteristic function (as inverse fourier transform) is used.

        :"cumulants": The asymptotic Cornish-Fisher expansion according to Lee and Lee (1991) is used. Only available if cumulants exist.

        :"luggannini": The saddlepoint approximation according to Luggannini and Rice (1980) is used. Only available if the cumulant generating function exists.

        For most distributions additional algorithms are available, which are listed in the documentation of the distribution class.

        """
        self.__pdf_method = x

    def set_cdf_algorithm(self, x):
        r"""
        Sets the algorithm used for the calculation of the cdf. The default is "auto",
        which will select the algorithm automatically. Choices which are always available are

        :"auto": An automatic choice of algorithm

        :"quad_pdf": Numerical integration of the pdf is used

        :"gil_pelaez": Numerical integration of the characteristic function according to Gil-Pelaez (1949) is used

        :"cumulants": The asymptotic Cornish-Fisher expansion according to Lee and Lee (1991) is used. Only available if cumulants exist

        :"luggannini": The saddlepoint approximation according to Luggannini and Rice (1980) is used. Only available if the cumulant generating function exists

        For most distributions additional algorithms are available, which are listed in the documentation of the distribution class.
        """
        self.__cdf_method = x

    def cdf(self, x):
        r"""
        Returns the cumulative distribution function.
        """
        return None

    def logcdf(self, x):
        r"""
        Returns the natural logaritm of the cumulative distribution function.
        """
        return self.ctx.log(self.cdf(self.ctx.t(x)))

    def sf(self, x):
        r"""
        """
        return 1 - self.cdf(self.ctx.t(x))

    def logsf(self, x):
        r"""
        Returns the natural logaritm of the survival function.
        """
        return self.ctx.log(self.sf(self.ctx.t(x)))

    def qtf(self, q):
        r"""
        Returns the percentage point function (qtf)
        """
        return None

    def isf(self, q):
        r"""
        Returns the inverse survival function (isf)
        """
        return self.qtf(1-self.ctx.t(q))


    def mode(self):
        r"""
        Returns the mode of the distribution.
        """
        return None

    def median(self):
        r"""
        '''Returns the median of the distribution.
        """
        return self.qtf(0.5)

    def mean(self):
        r"""
        Returns the mean of the distribution.
        """
        kappa = self.cumulants(1)
        return kappa[1]


    def variance(self):
        r"""
        Returns the variance of the distribution.
        """
        kappa = self.cumulants(2)
        return kappa[2]


    def stdev(self):
        r"""
        '''Returns the standard deviation of the distribution.
        """
        return self.ctx.sqrt(self.variance())


    def skewness(self):
        r"""
        Returns the skewness of the distribution.
        """
        kappa = self.cumulants(3)
        return kappa[3]/self.ctx.sqrt(kappa[2]*kappa[2]*kappa[2])


    def kurtosis(self):
        r"""
        Returns the kurtosis of the distribution.
        """
        return self.kurtosis_excess() + 3


    def kurtosis_excess(self):
        r"""
        Returns the kurtosis excess of the distribution.
        """
        kappa = self.cumulants(4)
        return kappa[4] / (kappa[2] * kappa[2])




    def c_x(self, t):
        r"""
        Returns the characteristic function.
        """
        return None   # integration via pdf

    def gil_pelaez_imag(self, t):
        r"""
        Returns the imaginary part of the Gil-Pelaez integral, which is used to
        calculated the probability density function (pdf) from the characteristic
        function.
        """
        phi = self.c_x(t)
        z = self.ctx.exp(-t*self.__x*self.ctx.j) * phi
        result = z.imag / t
        return result   # convenience function for Gil-Pelaez inversion, cdf

    def gil_pelaez_real(self, t):
        r"""
        Returns the real part of the Gil-Pelaez integral, which is used to
        calculated the cumulative distribution function (cdf) from the characteristic
        function.
        """
        phi = self.c_x(t)
        z = self.ctx.exp(-t*self.__x*self.ctx.j) * phi
        result = z.real
        return result   # convenience function for Gil-Pelaez inversion, pdf

    def gil_pelaez_cos(self, t):
        r"""
        Returns the cosine part of the Gil-Pelaez integral, which is used to
        calculated the cumulative distribution function (cdf) from the characteristic
        function.
        """
        phi = self.c_x(t)
        result = self.ctx.cos(-t*self.__x) * phi.imag/t
        return result  # convenience function for Gil-Pelaez inversion, cdf

    def gil_pelaez_sin(self, t):
        r"""
        '''Returns the sine part of the Gil-Pelaez integral, which is used to
        calculated the cumulative distribution function (cdf) from the characteristic
        function.
        """
        phi = self.c_x(t)
        result = self.ctx.sin(-t*self.__x) * phi.real/t
        return result  # convenience function for Gil-Pelaez inversion, cdf


    def m_x(self, t):
        r"""
        Returns the moment generating function from the characteristic function
        """
        ctx = self.ctx
        t = ctx.t(t)
        res = self.c_x(-t * ctx.j)
        if (ctx.imag(res) == ctx.t(0)):
            res = ctx.real(res)
        return res



    def k_x(self, t):
        r"""
        Returns the cumulant generating function from the characteristic function
        """
        ctx = self.ctx
        t = ctx.t(t)
        m = self.m_x(t)
        res = ctx.log(m)
        return res



    def kderiv_x(self, t):
        r"""
        Returns the first k derivatives of the cumulant generating function
        """
        return None   # numerical deriative

    def saddleppoint(self, t):
        r"""
        Returns the solution to the saddlepoint equation
        """
        return None  # numerical calculation with standard starter



    def moments(self, k):
        r"""
        Returns the moments from the cumulants
        """
        ctx = self.ctx
        kappa = self.cumulants(k)
        return ctx.rawmoments_from_cumulants_list(kappa)


    def cumulants(self, k):
        r"""
        Returns the cumulants from the raw moments
        """
        ctx = self.ctx
        mu = self.moments(k)
        return ctx.cumulants_from_rawmoments_list(mu)



# %% 17 Base class for random variables with univariate continuous distribution
    #functions


class ctx_rv_cont(ctx_rv_base):
    r"""
    Basic text for a univariate continuous distribution
    """
    __doc__ += ctx_rv_base.__doc__

    def __init__(self):
        pass

    def pdf(self, x):
        r"""
        Returns the probability density function.
        The probability density function is typically given in explicit from.
        However, it can also be calculated from other functions:
        """
        return None

    def logpdf(self, x):
        r"""
        Returns the natural logarithm of the probability density function.
        """
        return self.ctx.log(self.pdf(self.ctx.t(x)))



    def psf(self, x):
        r"""
        """
        return 1 / self.pdf(self.qtf(x))

    def hf(self, x):
        r"""
        Returns the hazard function.
        """
        return self.pdf(x) / self.sf(x)

    def chf(self, x):
        r"""
        Returns the cumulative hazard function.
        """
        return self.ctx.log(1 / self.sf(x))

    def entropy(self, x):
        r"""
        Returns the differential entropy.
        """
        return None

    def nllf(self, x):
        r"""
        Returns the negative loglikelihood function.
        """
        return None


# %% 18 Base class for random variables with univariate discrete distribution functions


class ctx_rv_discrete(ctx_rv_base):
    __a = 0
    __b = 1

    def __init__(self, mu=0.0, sigma=1.0):
        pass

    def pmf(self, x):
        r"""
        Returns the probability mass function.
        """
        return None


    def logpmf(self, x):
        r"""
        Returns the natural logarithm of the probability mass function.
        """
        return self.ctx.log(self.pdf(self.ctx.t(x)))

    def pgf(self, x):
        r"""
        """
        return None

    def pmf_vector(self, x):
        r"""
        """
        return None

    def entropy(self, x):
        r"""
        Returns the entropy.
        """
        return None


    def hf(self, x):
        r"""
        Returns the hazard function.
        """
        if self.sf(x)==0: return self.ctx.nan
        return self.pmf(x) / self.sf(x)

    def chf(self, x):
        r"""
        Returns the cumulative hazard function.
        """
        if self.sf(x)==0: return self.ctx.nan
        return self.ctx.log(1 / self.sf(x))





