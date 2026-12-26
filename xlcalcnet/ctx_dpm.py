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
    ctx_normal,   \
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






import string
from decimal import ROUND_FLOOR, ROUND_CEILING,  Decimal as D, getcontext as dec_context

from xlcalcnet import ctx_shared
from xlcalcnet import ctx07StatDataAnalysis
ctxm = ctx_shared.ctxUtil()
stat = ctx07StatDataAnalysis.inferential_statistics()



from xlcalcnet import ctx_ipm, ctx_mpm
ipm = ctx_ipm.ipm()
mpm = ctx_mpm.mpm()

from xlcalcnet import ctx_dp
dp = ctx_dp.DPContext()

from xlcalcnet import mathdp

DecCplx = mathdp.DecCplx
dec_ctx = mathdp.get_dec()






class dpm():

    # %% General functions





    def __init__(self):
        pass

    def scancomplexstring(self, s):
        s = ''.join(s.split())
        pos = 0
        for i in range(1, len(s)-1):
            if s[i] in ['+', '-']:
                if s[i-1] in string.digits:
                    if s[i+1] in string.digits:
                        pos = i
                        break
        if (pos == 0):
            x = s
            y = None
        else:
            if s[-1] not in ['j', 'J']:
                raise Exception(
                    "Malformed string: expected 'j' or 'J' at the end")
            else:
                x = s[:pos]
                y = s[pos:-1]
        return x, y

    def t(self, x=None, y=None):
        if y is None:
            if isinstance(x, D):
                return x
            elif (str(type(x)) == "<class 'xlcalcnet.mathdp.DecCplx'>"):
                return x
            elif isinstance(x, float) or isinstance(x, int):
                return D(str(x))
            elif isinstance(x, complex):
                y = str(x.imag)
                x = str(x.real)
                return DecCplx(x, y)
            elif mpm.ismpf(x):
                #print("x:", x)
                if mpm.abs(x) < mpm.t("1E-1000000"):
                    return D(str(0))
                if mpm.abs(x) > mpm.t("1E+1000000"):
                    if x>0: return D(str("inf"))
                    else: return D(str("-inf"))
                return D(str(x))
            elif mpm.ismpc(x):
                y = D(str(mpm.imag(x)))
                x = D(str(mpm.real(x)))
                return DecCplx(x, y)

            elif isinstance(x, str):
                x, y = self.scancomplexstring(x)
                if y is None:
                    return D(x)
        if y is not None:
            return DecCplx(x, y)



    def s(self, z, mantissa_dps=None):
        if mantissa_dps is None:
            mantissa_dps = mpm.dps
        f = "{0:." + str(mantissa_dps-1) + "E}"
        if not((str(type(z)) == "<class 'xlcalcnet.mathdp.DecCplx'>") or isinstance(z, D)):
            z = self.t(z)
        if isinstance(z, D):
            return f.format(z)
        else:
            #print("z: ", z)
            y = z.imag
            sy = f.format(y)
            x = z.real
            sx = f.format(x)
            p = " + "
            if sx[0] == '-':
                p = " - "
                sy = sy[1:]
            return "(" + sx + p + sy + "j)"

    def _fm1(self, fun, dec_z1):
        z1 = mpm.t(str(dec_z1))
        res = fun(z1)
        return self.t(res)

    def _fm2(self, fun, dec_z1, dec_z2):
        z1 = mpm.t(dec_z1)
        z2 = mpm.t(dec_z2)
        res = fun(z1, z2)
        return self.t(res)

    def _fm2b(self, fun, dec_z1, dec_z2, b):
        z1 = mpm.t(dec_z1)
        z2 = mpm.t(dec_z2)
        res = fun(z1, z2, b)
        return self.t(res)

    def _fm3(self, fun, dec_z1, dec_z2, dec_z3):
        z1 = mpm.t(dec_z1)
        z2 = mpm.t(dec_z2)
        z3 = mpm.t(dec_z3)
        res = fun(z1, z2, z3)
        return self.t(res)

    def _fm3b(self, fun, dec_z1, dec_z2, dec_z3, b):
        z1 = mpm.t(dec_z1)
        z2 = mpm.t(dec_z2)
        z3 = mpm.t(dec_z3)
        res = fun(z1, z2, z3, b)
        return self.t(res)

    def _fm4(self, fun, dec_z1, dec_z2, dec_z3, dec_z4):
        z1 = mpm.t(dec_z1)
        z2 = mpm.t(dec_z2)
        z3 = mpm.t(dec_z3)
        z4 = mpm.t(dec_z4)
        res = fun(z1, z2, z3, z4)
        return self.t(res)

    def _f1(self, fun, x):
        if isinstance(x, D):
            #print("branch to _f1r")
            return self._f1r(fun, x)
        else:
            #print("branch to _f1c")
            return self._f1c(fun, x)

    def _f1r(self, fun, x):
        str_x1 = str(x)
        #print("str_x1: ", str_x1)
        start_dps = dec_context().prec
        targetstr = str("1.0E-" + str(start_dps))
        target = mpm.t(targetstr)
        finished = False
        work_dps = mpm.dps // 2
        fzero = mpm.t(0.0)
        tries = 1
        # !!! TODO: check first whether result is real; if not, switch to _f1c
        while not(finished and tries < 10):
            tries = tries + 1
            work_dps = work_dps * 2
            dec_context().prec = work_dps
            mpm.dps = work_dps
            ipm.dps = work_dps
            iv_x1 = ipm.t(str_x1)
            #print("iv_x1: ", iv_x1)
            iv_res = fun(iv_x1)
            #print("iv_res: ", iv_res)
            mid_ = mpm.t(iv_res.mid)
            #print("iv_res.mid: ", mid_)
            delta_ = mpm.t(iv_res.delta)
            #print("iv_res.delta: ", delta_)

            if ((mpm.fabs(mid_) == fzero) and ((mpm.fabs(delta_) == fzero))):
                #print("in case 1")
                finished = True
            elif ((mpm.fabs(mid_) == fzero) and ((mpm.fabs(delta_) != fzero))):
                finished = False
                #print("in case 2")
            else:
                ratio_ = delta_ / mid_
                #print("ratio_: ", ratio_)
                finished = (mpm.fabs(ratio_) < target)
                #print("finished: ", finished)

        mpm.dps = start_dps
        dec_context().prec = start_dps
        ipm.dps = start_dps
        dec_res = D(str(mid_))
        return dec_res

    def _f1c(self, fun, x):
        str_x1 = str(x)
        start_dps = dec_context().prec
        targetstr = str("1.0E-" + str(start_dps))
        target = mpm.t(targetstr)
        #print("target: ", target)
        finished_real = False
        finished_imag = False
        finished = finished_real and finished_imag
        work_dps = mpm.dps // 2
        fzero = mpm.t(0.0)
        tries = 1
        while not(finished and tries < 10):
            tries = tries + 1
            work_dps = work_dps * 2
            dec_context().prec = work_dps
            mpm.dps = work_dps
            ipm.dps = work_dps
            #print("str_x1: ", str_x1)
            iv_x1 = ipm.t(str_x1)
            #print("iv_x1: ", iv_x1)
            iv_res_cplx = fun(iv_x1)
            #print("iv_res_cplx: ", iv_res_cplx)

            iv_res = ipm.real(iv_res_cplx)
            #print("iv_res: ", iv_res)
            mid_re = mpm.t(iv_res.mid)
            #print("mid_re: ", mid_re)
            delta_re = mpm.t(iv_res.delta)
            #print("delta_re: ", delta_re)

            if ((mpm.fabs(mid_re) == fzero) and ((mpm.fabs(delta_re) == fzero))):
                #print("in case 1")
                finished_real = True
            elif ((mpm.fabs(mid_re) == fzero) and ((mpm.fabs(delta_re) != fzero))):
                finished_real = False
                #print("in case 2")
            else:
                ratio_re = delta_re / mid_re
                #print("ratio_re: ", ratio_re)
                finished_real = (mpm.fabs(ratio_re) < target)
                #print("finished_real: ", finished_real)

            iv_res = ipm.imag(iv_res_cplx)
            #print("iv_res: ", iv_res)
            mid_im = mpm.t(iv_res.mid)
            #print("mid_im: ", mid_im)
            delta_im = mpm.t(iv_res.delta)
            #print("delta_im: ", delta_im)
            if ((mpm.fabs(mid_im) == fzero) and ((mpm.fabs(delta_im) == fzero))):
                #print("in case 1")
                finished_imag = True
            elif ((mpm.fabs(mid_im) == fzero) and ((mpm.fabs(delta_im) != fzero))):
                finished_imag = False
                #print("in case 2")
            else:
                ratio_im = delta_im / mid_im
                #print("ratio_im: ", ratio_im)
                finished_imag = (mpm.fabs(ratio_im) < target)
                #print("finished_imag: ", finished_imag)

            finished = finished_real and finished_imag

        mpm.dps = start_dps
        dec_context().prec = start_dps
        ipm.dps = start_dps
        if (mpm.fabs(mid_im) == fzero):
            dec_res = D(str(mid_re))
        else:
            dec_res = DecCplx(str(mid_re), str(mid_im))
        #dec_res = str(mid_re) + "  " + str(mid_im)

        return dec_res

    def _f2(self, fun, z1, z2):
        if isinstance(z1, D) and isinstance(z2, D):
            #print("branch to _f1r")
            return self._f2r(fun, z1, z2)
        else:
            #print("branch to _f1c")
            return self._f2c(fun, z1, z2)

    def _f2r(self, fun, z1, z2):
        str_z1 = str(z1)
        str_z2 = str(z2)
        start_dps = dec_context().prec
        targetstr = str("1.0E-" + str(start_dps))
        target = mpm.t(targetstr)
        finished = False
        work_dps = mpm.dps // 2
        fzero = mpm.t(0.0)
        tries = 1
        while not(finished and tries < 10):
            tries = tries + 1
            work_dps = work_dps * 2
            dec_context().prec = work_dps
            mpm.dps = work_dps
            ipm.dps = work_dps
            iv_z1 = ipm.t(str_z1)
            iv_z2 = ipm.t(str_z2)
            iv_res = fun(iv_z1, iv_z2)
            #print("iv_res: ", iv_res)
            mid_ = mpm.t(iv_res.mid)
            #print("iv_res.mid: ", mid_)
            delta_ = mpm.t(iv_res.delta)
            #print("iv_res.delta: ", delta_)

            if ((mpm.fabs(mid_) == fzero) and ((mpm.fabs(delta_) == fzero))):
                #print("in case 1")
                finished = True
            elif ((mpm.fabs(mid_) == fzero) and ((mpm.fabs(delta_) != fzero))):
                finished = False
                #print("in case 2")
            else:
                ratio_ = delta_ / mid_
                #print("ratio_: ", ratio_)
                finished = (mpm.fabs(ratio_) < target)
                #print("finished: ", finished)

        mpm.dps = start_dps
        dec_context().prec = start_dps
        ipm.dps = start_dps
        dec_res = D(str(mid_))
        return dec_res

    def _f2c(self, fun, z1, z2):
        str_z1 = str(z1)
        str_z2 = str(z2)
        start_dps = dec_context().prec
        targetstr = str("1.0E-" + str(start_dps))
        target = mpm.t(targetstr)
        #print("target: ", target)
        finished_real = False
        finished_imag = False
        finished = finished_real and finished_imag
        work_dps = mpm.dps // 2
        fzero = mpm.t(0.0)
        tries = 1
        while not(finished and tries < 10):
            tries = tries + 1
            work_dps = work_dps * 2
            dec_context().prec = work_dps
            mpm.dps = work_dps
            ipm.dps = work_dps

            iv_z1 = ipm.t(str_z1)
            iv_z2 = ipm.t(str_z2)
            iv_res_cplx = fun(iv_z1, iv_z2)
            #print("iv_res_cplx: ", iv_res_cplx)

            iv_res = ipm.real(iv_res_cplx)
            #print("iv_res: ", iv_res)
            mid_re = mpm.t(iv_res.mid)
            #print("mid_re: ", mid_re)
            delta_re = mpm.t(iv_res.delta)
            #print("delta_re: ", delta_re)

            if ((mpm.fabs(mid_re) == fzero) and ((mpm.fabs(delta_re) == fzero))):
                #print("in case 1")
                finished_real = True
            elif ((mpm.fabs(mid_re) == fzero) and ((mpm.fabs(delta_re) != fzero))):
                finished_real = False
                #print("in case 2")
            else:
                ratio_re = delta_re / mid_re
                #print("ratio_re: ", ratio_re)
                finished_real = (mpm.fabs(ratio_re) < target)
                #print("finished_real: ", finished_real)

            iv_res = ipm.imag(iv_res_cplx)
            #print("iv_res: ", iv_res)
            mid_im = mpm.t(iv_res.mid)
            #print("mid_im: ", mid_im)
            delta_im = mpm.t(iv_res.delta)
            #print("delta_im: ", delta_im)
            if ((mpm.fabs(mid_im) == fzero) and ((mpm.fabs(delta_im) == fzero))):
                #print("in case 1")
                finished_imag = True
            elif ((mpm.fabs(mid_im) == fzero) and ((mpm.fabs(delta_im) != fzero))):
                finished_imag = False
                #print("in case 2")
            else:
                ratio_im = delta_im / mid_im
                #print("ratio_im: ", ratio_im)
                finished_imag = (mpm.fabs(ratio_im) < target)
                #print("finished_imag: ", finished_imag)

            finished = finished_real and finished_imag

        mpm.dps = start_dps
        dec_context().prec = start_dps
        ipm.dps = start_dps
        if (mpm.fabs(mid_im) == fzero):
            dec_res = D(str(mid_re))
        else:
            dec_res = DecCplx(str(mid_re), str(mid_im))
        #dec_res = str(mid_re) + "  " + str(mid_im)

        return dec_res

    def _f3(self, fun, z1, z2, z3):
        if isinstance(z1, D) and isinstance(z2, D) and isinstance(z3, D):
            #print("branch to _f1r")
            return self._f3r(fun, z1, z2, z3)
        else:
            #print("branch to _f1c")
            return self._f2c(fun, z1, z2, z3)

    def _f3r(self, fun, z1, z2, z3):
        str_z1 = str(z1)
        str_z2 = str(z2)
        str_z3 = str(z3)
        # print(str_z1,str_z2,str_z3)
        start_dps = dec_context().prec
        targetstr = str("1.0E-" + str(start_dps))
        target = mpm.t(targetstr)
        finished = False
        work_dps = mpm.dps // 2
        fzero = mpm.t(0.0)
        tries = 1
        while not(finished and tries < 10):
            tries = tries + 1
            work_dps = work_dps * 2
            dec_context().prec = work_dps
            mpm.dps = work_dps
            ipm.dps = work_dps
            iv_z1 = ipm.t(str_z1)
            iv_z2 = ipm.t(str_z2)
            iv_z3 = ipm.t(str_z3)
            iv_res = fun(iv_z1, iv_z2, iv_z3)
            #print("iv_res: ", iv_res)
            mid_ = mpm.t(iv_res.mid)
            #print("iv_res.mid: ", mid_)
            delta_ = mpm.t(iv_res.delta)
            #print("iv_res.delta: ", delta_)

            if ((mpm.fabs(mid_) == fzero) and ((mpm.fabs(delta_) == fzero))):
                #print("in case 1")
                finished = True
            elif ((mpm.fabs(mid_) == fzero) and ((mpm.fabs(delta_) != fzero))):
                finished = False
                #print("in case 2")
            else:
                ratio_ = delta_ / mid_
                #print("ratio_: ", ratio_)
                finished = (mpm.fabs(ratio_) < target)
                #print("finished: ", finished)

        mpm.dps = start_dps
        dec_context().prec = start_dps
        ipm.dps = start_dps
        dec_res = D(str(mid_))
        return dec_res

    def _f3c(self, fun, z1, z2, z3):
        str_z1 = str(z1)
        str_z2 = str(z2)
        str_z3 = str(z3)
        start_dps = dec_context().prec
        targetstr = str("1.0E-" + str(start_dps))
        target = mpm.t(targetstr)
        #print("target: ", target)
        finished_real = False
        finished_imag = False
        finished = finished_real and finished_imag
        work_dps = mpm.dps // 2
        fzero = mpm.t(0.0)
        tries = 1
        while not(finished and tries < 10):
            tries = tries + 1
            work_dps = work_dps * 2
            dec_context().prec = work_dps
            mpm.dps = work_dps
            ipm.dps = work_dps

            iv_z1 = ipm.t(str_z1)
            iv_z2 = ipm.t(str_z2)
            iv_z3 = ipm.t(str_z3)
            iv_res_cplx = fun(iv_z1, iv_z2, iv_z3)
            #print("iv_res_cplx: ", iv_res_cplx)

            iv_res = ipm.real(iv_res_cplx)
            #print("iv_res: ", iv_res)
            mid_re = mpm.t(iv_res.mid)
            #print("mid_re: ", mid_re)
            delta_re = mpm.t(iv_res.delta)
            #print("delta_re: ", delta_re)

            if ((mpm.fabs(mid_re) == fzero) and ((mpm.fabs(delta_re) == fzero))):
                #print("in case 1")
                finished_real = True
            elif ((mpm.fabs(mid_re) == fzero) and ((mpm.fabs(delta_re) != fzero))):
                finished_real = False
                #print("in case 2")
            else:
                ratio_re = delta_re / mid_re
                #print("ratio_re: ", ratio_re)
                finished_real = (mpm.fabs(ratio_re) < target)
                #print("finished_real: ", finished_real)

            iv_res = ipm.im(iv_res_cplx)
            #print("iv_res: ", iv_res)
            mid_im = mpm.t(iv_res.mid)
            #print("mid_im: ", mid_im)
            delta_im = mpm.t(iv_res.delta)
            #print("delta_im: ", delta_im)
            if ((mpm.fabs(mid_im) == fzero) and ((mpm.fabs(delta_im) == fzero))):
                #print("in case 1")
                finished_imag = True
            elif ((mpm.fabs(mid_im) == fzero) and ((mpm.fabs(delta_im) != fzero))):
                finished_imag = False
                #print("in case 2")
            else:
                ratio_im = delta_im / mid_im
                #print("ratio_im: ", ratio_im)
                finished_imag = (mpm.fabs(ratio_im) < target)
                #print("finished_imag: ", finished_imag)

            finished = finished_real and finished_imag

        mpm.dps = start_dps
        dec_context().prec = start_dps
        ipm.dps = start_dps
        if (mpm.fabs(mid_im) == fzero):
            dec_res = D(str(mid_re))
        else:
            dec_res = DecCplx(str(mid_re), str(mid_im))
        #dec_res = str(mid_re) + "  " + str(mid_im)

        return dec_res


# %% 2 Contexts and a minimal set of context functions




# %%%  2.1 Contexts in xlcalcnet: common interface


# 2.1.2 Obtaining the name of a context
    @property
    def name(self):
        return "dpm"

    @property
    def fmtname(self):
        return "    dpm"

    @property
    def realctx(self):
        return self

    @property
    def cplxctx(self):
        return self

    def fmt(self, z):
        z = self.t(z)
        if (z==self.t(0)):
            z=self.t(0)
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
        return dp.mpf

    @property
    def complextype(self):
        return dp.mpc


# 2.1.2 Creating a real number
    def mpf(self, x):
        return dp.mpf(x)

# 2.1.3 Creating a complex number
    def mpc(self, x, y=None):
        return dp.mpc(x, y)

# 2.1.4 Getting and setting the current precision (in bits)
    @property
    def prec(self):
        return dp.prec

    @prec.setter
    def prec(self, value):
        dp.prec = int(value)

# 2.1.5 Getting and setting the current decimal precision (in digits)
    @property
    def dps(self):
        return dp.dps

    @dps.setter
    def dps(self, value):
        dp.dps = int(value)

# 2.1.6 Getting and setting the current decimal precision (in digits)
    @property
    def pretty(self):
        return dp.pretty

    @pretty.setter
    def pretty(self, value):
        dp.pretty = bool(value)




# %%%  2.2 Arithmetic operations

# This is implemented in fp, mp, iv, dp, gp, ap


    def fma(self, x, y, z):
        return x * y + z

    def fmax(self, x, y):
        if (x >= y): return x
        else: return y

    def fmin(self, x, y):
        if (x <= y): return x
        else: return y




    def fadd(self, x, y, **kwargs):
        return dp.fadd(x, y, **kwargs)

    def fsub(self, x, y, **kwargs):
        return dp.fsub(x, y, **kwargs)

    def fneg(self, x, **kwargs):
        return dp.fneg(x, **kwargs)

    def fmul(self, x, y, **kwargs):
        return dp.fmul(x, y, **kwargs)

    def fdiv(self, x, y, **kwargs):
        return dp.fdiv(x, y, **kwargs)

##    def fmod(self, x, y):
##        return dp.fmod(x, y)

    def fsum(self, terms, absolute=False, squared=False):
        return dp.fsum(terms, absolute, squared)

    def fprod(self, factors):
        return dp.fprod(factors)

    def fdot(self, A, B=None, conjugate=False):
        return dp.fdot(A, B, conjugate)




# %%%  2.3 Functions related to intervals and balls

# 2.3.1 Middle value of an interval or ball
    def mid(self, z):
        z = self.t(z)
        return z

# 2.3.2 Radius of an interval or ball
    def radius(self, z):
        return self.t(0)

# 2.3.3 Left border of an interval or ball
    def left(self, z):
        z = self.t(z)
        return z

# 2.3.4 Left border of an interval or ball
    def right(self, z):
        z = self.t(z)
        return z

# 2.3.5 Absolute value of the left end of an interval
    def absmin(self, z):
        return dp.absmin(z)

# 2.3.6 Absolute value of the right end of an interval
    def absmax(self, z):
        return dp.absmax(z)




# %%%  2.4 Complex components


    def abs(self, z):
        z = self.t(z)
        if isinstance(z, D):
            if z < 0:
                return -z
            else:
                return +z
        else:
            return self.hypot(z.real, z.imag)

    def fabs(self, z):
        z = self.t(z)
        if isinstance(z, D):
            if z < 0:
                return -z
            else:
                return +z
        else:
            return self.hypot(z.real, z.imag)


    def sign(self, z):
        z = self.t(z)
        if z == 0:
            return self.t(0)
        if isinstance(z, D):
            if z < 0:
                return self.t(-1)
            else:
                return self.t(+1)
        else:
            return z / self.fabs(z)

    def re(self, z):
        z = self.t(z)
        return z.real

    def real(self, z):
        z = self.t(z)
        return z.real

    def im(self, z):
        z = self.t(z)
        return z.imag

    def imag(self, z):
        z = self.t(z)
        return z.imag

    def arg(self, z):
        return self.phase(z)

    def phase(self, z):
        z = self.t(z)
        if isinstance(z, D):
            if z < 0:
                res = self.pi
                return res
            else: return self.t(0)
        else:
            return self.atan2(z.imag, z.real)

    def conj(self, z):
        z = self.t(z)
        if isinstance(z, D):
            return +z
        else:
            return DecCplx(z.real, -z.imag)

    def polar(self, z):
        return dp.polar(z)

    def rect(self, r, phi):
        return dp.rect(r, phi)



# %%%  2.5 Integer and fractional parts

    def floor(self, z):
        z = self.t(z)
        return z.to_integral_value(rounding=ROUND_FLOOR)

    def ceil(self, z):
        z = self.t(z)
        return z.to_integral_value(rounding=ROUND_CEILING)



    def rint(self, z):
        return self.nint(z)

    def nearbyint(self, z):
        return self.nint(z)



    def round(self, z):
        z = self.t(z)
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



    def nint(self, z):
        return dp.nint(z)

    def frac(self, z):
        return dp.frac(z)




# %%%  2.6 Tolerances and approximate comparisons

    def chop(self, x, tol=None):
        return dp.chop(x, tol)

    def almosteq(self, s, t, rel_eps=None, abs_eps=None):
        return dp.almosteq(s, t, rel_eps, abs_eps)


# %%%  2.7 Properties of numbers

    def signbit(self, z):
        if (z < 0): return 1
        else: return 0



    def ismpf(self, z):
        return dp.ismpf(z)

    def ismpc(self, z):
        return dp.ismpc(z)


    def isinf(self, z):
        return dp.isinf(z)




    def isposinf(self, z):
        z = self.t(z)
        return dp.isinf(z) and z>0

    def isneginf(self, z):
        z = self.t(z)
        return dp.isinf(z) and z<0

    def iszero(self, z):
        z = self.t(z)
        return z==0

    def isone(self, z):
        z = self.t(z)
        return z==1

    def isinteger(self, z):
        z = self.t(z)
        return dp.isint(z)





    def isnan(self, z):
        return dp.isnan(z)

    def isnormal(self, z):
        return dp.isnormal(z)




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








    def isfinite(self, z):
        return dp.isfinite(z)

    def isint(self, z):
        return dp.isint(z)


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
        return dp.ldexp(x, n)

    def scalbn(self, x, n):
        return self.ldexp(x, n)

    def scalbln(self, x, n):
        return self.ldexp(x, n)



    def frexp(self, x):
        return dp.frexp(x)


    def logb(self, z):
        z = self.t(z)
        res = self.frexp(z)
        return self.t(res[1] - 1)


    def ilogb(self, z):
        z = self.t(z)
        res = self.frexp(z)
        return int(res[1] - 1)


    def mag(self, x):
        return dp.mag(x)

    def nint_distance(self, x):
        return dp.nint_distance(x)


    def modf(self, x):
        x = self.t(x)
        return (self.trunc(x), self.fractionalpart(x))

    def fmod(self, x, y):
        x = self.t(x)
        y = self.t(y)
        c = dec_context()
        return c.remainder(x, y)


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
        c = dec_context()
        return c.remainder_near(x, y)


    def remquo(self, x, y):
        from xlcalcnet import ereal
        res1 = ereal.remquo(x, y)
        i1 = int(res1.Item2)
        res0 = self.remainder(x,y)
        return (res0, i1)




    def ulp(self, x):
        x = self.t(x)
        if x < 0: return self.ulp(-x)
        if self.isposinf(x): return x
        if self.iszero(x): return self.minposvalue()
        res0 = self.nextafter(x, self.inf)
        res = res0 - x
        return res

    def epsilon(self):
        return self.eps

    def maxvalue(self):
        from decimal import Context, MAX_EMAX
        d = Context(Emax=MAX_EMAX, prec=1).create_decimal('9e'+str(MAX_EMAX))
        return d

    def lowestvalue(self):
        from decimal import Context, MAX_EMAX
        d = Context(Emax=MAX_EMAX, prec=1).create_decimal('-9e'+str(MAX_EMAX))
        #d = -d
        return d

    def minposvalue(self):
        from decimal import Context, MIN_EMIN
        d = Context(Emin=MIN_EMIN, prec=1).create_decimal('9e'+str(MIN_EMIN))
        return d


    def nextafter(self, x, y):
        # See https://docs.python.org/3/library/math.html#math.nextafter
        x = self.t(x)
        y = self.t(y)
        return x.next_toward(y)



# %%%  2.8 Number generation


    def fraction(self, p, q):
        return dp.fraction(p, q)

    def rand(self):
        return dp.rand()

    def arange(self, *args):
        return dp.arange(*args)

    def linspace(self, *args, **kwargs):
        return dp.arange(*args, **kwargs)




# %%%  2.9 Exact mathematical constants

    @property
    def zero(self):
        return +dp.zero

    @property
    def negzero(self):
        return -dp.zero

    @property
    def one(self):
        return +dp.one

    @property
    def j(self):
        return +dp.j

    @property
    def onej(self):
        return +dp.j

    @property
    def inf(self):
        return +dp.inf

    @property
    def ninf(self):
        return +dp.ninf

    @property
    def neginf(self):
        return +dp.ninf

    @property
    def nan(self):
        return +dp.nan






# %%%  2.10 Mathematical Constants

    @property
    def eps(self):
        return +dp.eps

    @property
    def ln2(self):
        return +dp.ln2

    @property
    def ln10(self):
        return +dp.ln10

    @property
    def pi(self):
        return +dp.pi

    @property
    def e(self):
        return +dp.e

    @property
    def euler(self):
        return +dp.euler

    @property
    def egamma(self):
        return +dp.euler

    @property
    def phi(self):
        return +dp.phi

    @property
    def catalan(self):
        return +dp.catalan

    @property
    def khinchin(self):
        return +dp.khinchin

    @property
    def glaisher(self):
        return +dp.glaisher

    @property
    def apery(self):
        return +dp.apery

    @property
    def degree(self):
        return +dp.degree




# %%%  2.11 Utility functions


    def matrix(self, n, m):
        return dp.matrix(n,m)


    def convert(self, z):
        return self.t(z)

    def mpmathify(self, z):
        return self.t(z)


    def nstr(self, x, n=6, **kwargs):
        return dp.nstr(x, n, **kwargs)

    def nprint(self, x, n=6, **kwargs):
        return dp.nprint(x, n, **kwargs)


# dispose later

    def to_float(self, z):
        return float(z)

    def to_mpf(self, z):
        return mpm.t(str(z))

    def from_mpf(self, z):
        return D(str(z))



# %%%  2.12 Precision management


    def autoprec(self, f, maxprec=None, catch=(), verbose=False):
        return dp.autoprec(f, maxprec, catch, verbose)

    def workprec(self, n, normalize_output=False):
        return dp.workprec(n, normalize_output)

    def workdps(self, n, normalize_output=False):
        return dp.workdps(n, normalize_output)

    def extraprec(self, n, normalize_output=False):
        return dp.extraprec(n, normalize_output)

    def extradps(self, n, normalize_output=False):
        return dp.extradps(n, normalize_output)



# %%%  2.13 Performance and debugging


    def memoize(self, f):
        return dp.memoize(f)

    def maxcalls(self, f, N):
        return dp.maxcalls(f, N)

# monitor and timing are not ctx functions


# %%%  2.14 Additonal functionality


    def plot(self, f, xlim=[- 5, 5], ylim=None, points=200, file=None, dpi=None, singularities=[], axes=None):
        res = dp.plot(f, xlim, ylim, points, file, dpi, singularities, axes)
        return res



# %% 3 Scalar elementary functions

# %%%  3.1 Exponential and related functions


    def exp(self, z):
        z = self.t(z)
        if self.isnan(z): return self.nan
        if self.isinf(z): return self.inf

        if isinstance(z, D) and self.isnumber(z) and (z < self.t(1000000)):
            #print("z:", z)
            return z.exp()   # use the built-in routine
        else:
            return self._f1(ipm.exp, z)

    def expj(self, z):
        z = self.t(z)
        if isinstance(z, D):
            z = DecCplx(z, D(0))
        return self._f1(ipm.expj, z)

    def expjpi(self, z):
        z = self.t(z)
        if isinstance(z, D):
            z = DecCplx(z, D(0))
        return self._f1(ipm.expjpi, z)

    def exp10(self, z):
        z = self.t(z)
        return self._f1(ipm.exp10, z)

    def exp2(self, z):
        z = self.t(z)
        return self._f1(ipm.exp2, z)

    def expm1(self, z):
        z = self.t(z)
        return self._f1(ipm.expm1, z)

    def exp10m1(self, z):
        z = self.t(z)
        return self._f1(ipm.exp10m1, z)

    def exp2m1(self, z):
        z = self.t(z)
        return self._f1(ipm.exp2m1, z)

    def exprel(self, z):
        z = self.t(z)
        if (z == 0):
            return self.t(1)
        else:
            return self._f1(ipm.exprel, z)

    def logistic(self, z):
        z = self.t(z)
        return self._f1(ipm.logistic, z)


# %%%  3.2 Logarithms and related functions

##    def logb(self, z, b):
##        z = self.t(z)
##        b = self.t(b)
##        return self._f2(ipm.logb, z, b)

    def ln(self, z):
        z = self.t(z)
        if isinstance(z, D):
            return z.ln()   # use the built-in routine
        else:
            return self._f1(ipm.ln, z + self.t(0+0j))

    def log(self, z):
        z = self.t(z)
        if self.isnan(z): return self.nan
        if isinstance(z, D):
            #print("z:", z)
            if (z>=self.t(0)): return z.ln()   # use the built-in routine
            else: return self._f1(ipm.ln, z + self.t(0+0j))
        else:
            return self._f1(ipm.ln, z)

    def log1p(self, z):
        z = self.t(z)
        if self.isnan(z): return self.nan
        if isinstance(z, D):
            if (z < -1):
                z = z + self.t(0+0j)
        return self._f1(ipm.log1p, z)


    def log10(self, z):
        z = self.t(z)
        if self.isnan(z): return self.nan
        if isinstance(z, D):
            if (z>=0): return z.log10()   # use the built-in routine
            else: return self._f1(ipm.log10, z + self.t(0+0j))
        else:
            return self._f1(ipm.log10, z)

    def log2(self, z):
        z = self.t(z)
        if self.isnan(z): return self.nan
        if isinstance(z, D):
            if (z < 0):
                z = z + self.t(0+0j)
        return self._f1(ipm.log2, z)

    def log1mexp(self, z):
        z = self.t(z)
        return self._f1(ipm.log1mexp, z)


    def log2p1(self, z):
        return self.log1p(z) / self.ln2


    def log10p1(self, z):
        return self.log1p(z) / self.ln10

    def ln1mexp(self, z):
        z = self.t(z)
        return self._f1(ipm.ln1mexp, z)

    def ln1pexp(self, z):
        z = self.t(z)
        return self._f1(ipm.ln1pexp, z)

    def ln1pmx(self, z):
        z = self.t(z)
        return self._f1(ipm.ln1pmx, z)

    def logit(self, z):
        z = self.t(z)
        return self._f1(ipm.logit, z)



        m = self.t(m)
        z = self.t(z)
        return self._fm2(mpm.polygamma, m, z)

    def lambertw(self, z, k=0):
        return self.nan

    def lambert_wk(self, z, k=0):
        return self.nan

    def lambert_w0(self, z, k=0):
        '''Returns lambertw(z), the Lambert W function z.'''
        z = self.t(z)
        k = self.t(k)
        return self._fm2(mpm.lambert_w0, z, k)

    def lambert_wm1(self, z, k=0):
        '''Returns lambertw(z), the Lambert W function z.'''
        return self.nan

    def agm(self, a, b=1):
        return self.nan


# %%%  3.3 Square, roots and power functions

    def square(self, z):
        z = self.t(z)
        return z * z

    def sqr(self, z):
        '''Returns sqr(z) = z * z.'''
        z = self.t(z)
        return z * z

    def cube(self, z):
        '''Returns sqr(z) = z * z.'''
        z = self.t(z)
        return z * z * z


    def sqrt(self, z):
        z = self.t(z)
        if isinstance(z, D):
            if self.isnan(z): return self.nan
            if (z>=0): return z.sqrt()   # use the built-in routine
            else:
                z = -z
                res = z.sqrt()
                res = res * self.j
                return res
        else:
            return self._f1(ipm.sqrt, z)

    def rsqrt(self, z):
        res = self.sqrt(z)
        return 1/res

    def sqrt1pm1(self, z):
        z = self.t(z)
        return self._f1(ipm.sqrt1pm1, z)

    def cuberoot(self, z):
        z = self.t(z)
        return self._f1(ipm.cuberoot, z)

    def cbrt(self, z):
        z = self.t(z)
        return self._f1(ipm.cbrt, z)

    def nthroot(self, z, n):
        z = self.t(z)
        if isinstance(z, D):
            z = DecCplx(z, D(0))
        n = int(n)
        return self._f2(ipm.nthroot, z, n)

    def root_si(self, z, n):
        return self.nthroot(z, n)

    def unitroot(self, k, n):
        k = D(int(k))
        n = D(int(n))
        return self._f2c(ipm.unitroot, k, n)

    def hypot(self, a, b):
        a = self.t(a)
        b = self.t(b)
        return self._f2(ipm.hypot, a, b)

##    def power(self, a, b):
##        a = self.t(a)
##        b = self.t(b)
##        if isinstance(a, D) and isinstance(b, D):
##            return dec_context().power(a, b)   # use the built-in routine
##        else:
##            return self._f2(ipm.power, a, b)

    def power(self, a, b):
        a = self.t(a)
        b = self.t(b)
        return self._fm2(mpm.pow, a, b)


    def pow(self, a, b):
        return self.power(a, b)

    def pow_si(self, x, n):
        '''Returns pow(a, b) = exp(b*log(a)).'''
        return pow(x, n)

    def powm1(self, a, b):
        a = self.t(a)
        b = self.t(b)
        return self._f2(ipm.powm1, a, b)

    def pow1p(self, a, b):
        a = self.t(a)
        b = self.t(b)
        return self._f2(ipm.pow1p, a, b)

    def pow1pm1(self, a, b):
        a = self.t(a)
        b = self.t(b)
        return self._f2(ipm.pow1pm1, a, b)

    def fibonacci(self, n):
        n = self.t(n)
        return self._f1(ipm.fibonacci, n)

    def fibpoly(self, n, z):
        n = self.t(n)
        z = self.t(z)
        return self._f2(ipm.fibpoly, n, z)

    def lucas(self, n):
        n = self.t(n)
        return self._f1(ipm.lucas, n)

    def lucaspoly(self, n, z):
        n = self.t(n)
        z = self.t(z)
        return self._f2(ipm.lucaspoly, n, z)


# %%%  3.4 Trigonometric functions

    def radians(self, z):
        z = self.t(z)
        return z * self.degree

    def degrees(self, z):
        z = self.t(z)
        return z * 180 / self.pi

    def sin(self, z):
        z = self.t(z)
        return self._f1(ipm.sin, z)

    def cos(self, z):
        z = self.t(z)
        return self._f1(ipm.cos, z)

    def tan(self, z):
        z = self.t(z)
        return self._f1(ipm.tan, z)

    def sec(self, z):
        z = self.t(z)
        return self._f1(ipm.sec, z)

    def csc(self, z):
        z = self.t(z)
        return self._f1(ipm.csc, z)

    def cot(self, z):
        z = self.t(z)
        return self._f1(ipm.cot, z)

    def hav(self, z):
        z = self.t(z)
        return self._f1(ipm.hav, z)

    def sinpi(self, z):
        z = self.t(z)
        return self._f1(ipm.sin, z * self.pi)

    def cospi(self, z):
        z = self.t(z)
        return self._f1(ipm.cos, z * self.pi)

    def tanpi(self, z):
        z = self.t(z)
        return self._f1(ipm.tan, z * self.pi)

    def cotpi(self, z):
        z = self.t(z)
        return self._f1(ipm.cot, z * self.pi)

    def cscpi(self, z):
        z = self.t(z)
        return self._f1(ipm.csc, z * self.pi)

    def secpi(self, z):
        z = self.t(z)
        return self._f1(ipm.sec, z * self.pi)

    def sinc(self, z):
        z = self.t(z)
        return self._f1(ipm.sinc, z)

    def sincpi(self, z):
        z = self.t(z)
        return self._f1(ipm.sinc, z * self.pi)


# %%%  3.5 Hyperbolic functions

    def sinh(self, z):
        z = self.t(z)
        return self._f1(ipm.sinh, z)

    def cosh(self, z):
        z = self.t(z)
        return self._f1(ipm.cosh, z)

    def tanh(self, z):
        z = self.t(z)
        return self._f1(ipm.tanh, z)

    def sech(self, z):
        z = self.t(z)
        return self._f1(ipm.sech, z)

    def csch(self, z):
        z = self.t(z)
        return self._f1(ipm.csch, z)

    def coth(self, z):
        z = self.t(z)
        return self._f1(ipm.coth, z)


# %%%  3.6 Inverse trigonometric functions

    def asin(self, z):
        z = self.t(z)
        return self._f1c(ipm.asin, z)

    def acos(self, z):
        z = self.t(z)
        return self._f1c(ipm.acos, z)


    def atan(self, z):
        z = self.t(z)
        return self._f1c(ipm.atan, z)

    def atan2(self, x, y):
        return self._f2(ipm.atan2, x, y)


    def asec(self, z):
        z = self.t(z)
        return self._f1c(ipm.asec, z)

    def acsc(self, z):
        z = self.t(z)
        return self._f1c(ipm.acsc, z)

    def acot(self, z):
        z = self.t(z)
        return self._f1c(ipm.acot, z)

    def gd(self, z):
        z = self.t(z)
        return self._f1c(ipm.gd, z)

    def archav(self, z):
        z = self.t(z)
        return self._f1c(ipm.archav, z)


# %%%  3.7 Inverse hyperbolic functions

    def asinh(self, z):
        z = self.t(z)
        return self._f1c(ipm.asinh, z)

    def acosh(self, z):
        z = self.t(z)
        return self._f1c(ipm.acosh, z)

    def atanh(self, z):
        z = self.t(z)
        return self._f1c(ipm.atanh, z)

    def asech(self, z):
        z = self.t(z)
        # return self._f1c(ipm.asech, z) # infinite loop
        return z

    def acsch(self, z):
        z = self.t(z)
        return self._f1c(ipm.acsch, z)

    def acoth(self, z):
        z = self.t(z)
        return self._f1c(ipm.acoth, z)

    def arcgd(self, z):
        z = self.t(z)
        return self._f1c(ipm.arcgd, z)


# %%%  3.8 Factorials and related functions

    def factorial(self, n):
        n = self.t(n)
        return self._f1(ipm.factorial, n)

    def binomial(self, n, k):
        n = self.t(n)
        k = self.t(k)
        return self._f2(ipm.binomial, n, k) # infinite loop
        #return n

    def multinomial(self, n, k):
        raise Exception("NOT IMPLEMENTED")

    def rf(self, z, n):
        z = self.t(z)
        n = self.t(n)
        return self._f2(ipm.rf, z, n)

    def rising_factorial(self, z, n):
        z = self.t(z)
        n = self.t(n)
        return self._f2(ipm.rf, z, n)

    def ff(self, z, n):
        z = self.t(z)
        n = self.t(n)
        return self._f2(ipm.ff, z, n)

    def falling_factorial(self, z, n):
        z = self.t(z)
        n = self.t(n)
        return self._f2(ipm.falling_factorial, z, n)

    def fac2(self, z):
        z = self.t(z)
        return self._f1(ipm.fac2, z)

    def doublefactorial(self, z):
        z = self.t(z)
        return self._f1(ipm.fac2, z)


# %%%  3.9 Gamma function and related functions

    def gamma(self, z):
        z = self.t(z)
        return self._f1(ipm.gamma, z)

    def gamma1pm1(self, z):
        '''Returns gamma(z+1)-1.'''
        z = self.t(z)
        return self._f1(ipm.gamma1pm1, z)

    def rgamma(self, z):
        z = self.t(z)
        return self._f1(ipm.rgamma, z)

    def loggamma(self, z):
        z = self.t(z)
        return self._f1(ipm.loggamma, z)

    def lgamma(self, z):
        z = self.t(z)
        return self._f1(ipm.loggamma, z)

    def beta(self, a, b):
        a = self.t(a)
        b = self.t(b)
        return self._f2(ipm.beta, a, b)

    def gamma_ratio(self, a, b):
        a = self.t(a)
        b = self.t(b)
        return self._f2(ipm.gamma_ratio, a, b)

    def gamma_delta_ratio(self, a, delta):
        a = self.t(a)
        delta = self.t(delta)
        return self._f2(ipm.gamma_delta_ratio, a, delta)

    def catalan_c(self, z):
        z = self.t(z)
        return self._f1(ipm.catalan_c, z)


# %% 4 Real scalar functions


# %%% 4.1 Error functions for real arguments

    def real_erf(self, x):
        s = str(mpm.erf(x))
        return D(s)

    def real_erfc(self, x):
        s = str(mpm.erfc(x))
        return D(s)

    def real_erfinv(self, prob):
        prob = mpm.t(str(prob))
        s = str(mpm.erfinv(prob))
        return D(s)

    def real_erfcinv(self, prob):
        prob = mpm.t(str(prob))
        s = str(mpm.erfinv(1-prob))
        return D(s)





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


# 4.10.4 Normal maximum distribution,  rhoij = li*lj

    def dist_nmax_rhoij(self, k, rho):
        '''Normal maximum distribution, rhoij = li*lj'''
        return ctx_nmax_corr(self, k, rho)


# 4.10.5 Normal maximum modulus distribution,  rhoij = li*lj

    def dist_nmm_rhoij(self, k, rho):
        '''Normal maximum modulus distribution, equicorrelated case'''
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












# %%%  7.3 Discrete (non-lattice) distribution functions related to rank tests


# 7.3.1 Cochran-Friedman-Quade distribution, pmf

    def friedman_pmf(self, x, r, n, NN):
        return ctxm.friedman_pmf(self, x, r, n, NN)

# 7.3.2 Cochran-Friedman-Quade distribution, cdf and sf
    def friedman_cdf(self, x, r, n, NN, cdf=True):
        return ctxm.friedman_cdf(self, x, r, n, NN, cdf)

# 7.3.3 Cochran-Friedman-Quade distribution, qtf and isf
    def friedman_qtf(self, prob, r, n, NN, qtf=True):
        return ctxm.friedman_qtf(self, prob, r, n, NN, qtf)


# 7.3.4 Kruskal-Wallis distribution, pmf

    def kruskal_wallis_pmf(self, x, r, n, NN):
        return ctxm.kruskal_wallis_pmf(self, x, r, n, NN)

# 7.3.5 Kruskal-Wallis distribution, cdf and sf
    def kruskal_wallis_cdf(self, x, r, n, NN, cdf=True):
        return ctxm.kruskal_wallis_cdf(self, x, r, n, NN, cdf)

# 7.3.6 Kruskal-Wallis distribution, qtf and isf
    def kruskal_wallis_qtf(self, prob, r, n, NN, qtf=True):
        return ctxm.kruskal_wallis_qtf(self, prob, r, n, NN, qtf)


# %% 8 Pmf vectors, sums and integrals


# %%%  8.1 Recursive generation of pmf vectors for selected discrete distributions


# 8.1.1 Poisson distribution, pmf vector

    def poisson_pmf_vector(self, N):
        return ctxm.poisson_pmf_vector(self, N)

# 8.1.2 Binomial distribution, pmf vector
    def binomial_pmf_vector(self, N):
        return ctxm.binomial_pmf_vector(self, N)

# 8.1.3 Negative binomial distribution, pmf vector
    def negbinom_pmf_vector(self, N):
        return ctxm.negbinom_pmf_vector(self, N)

# 8.1.4 Hypergeometric distribution, pmf vector
    def hypergeometric_pmf_vector(self, N):
        return ctxm.hypergeometric_pmf_vector(self, N)


# 8.1.5 Noncentral hypergeometric distribution (Fisher), pmf vector

    def hypergeo_nc_pmf_vector(self, N):
        return ctxm.hypergeo_nc_pmf_vector(self, N)


# 8.1.6 Sign test distribution (under 𝐻0), pmf vector

    def signtest_pmf_vector(self, N):
        return ctxm.signtest_pmf_vector(self, N)


# 8.1.7 Wilcoxon 𝑇 distribution (under 𝐻0), pmf vector

    def wilcoxon_pmf_vector(self, N):
        return ctxm.wilcoxon_pmf_vector(self, N)

    def wilcoxon_full_vector(self, N, cdf=False, show=False, start=None, stop=None):
        return ctxm.wilcoxon_full_vector(self, N, cdf, show, start, stop)


# 8.1.8 Wilcoxon 𝑇 distribution (under Bennett alternatives), pmf vector

    def wilcoxon_bennett_pmf_vector(self, N):
        return ctxm.poisson_pmf_vector(self, N)


# 8.1.9 Kendall 𝑆 (or tau) distribution (under 𝐻0), pmf vector

    def kendall_tau_pmf_vector(self, n):
        return ctxm.kendall_tau_pmf_vector(self, n)

    def kendall_full_vector(self, N, cdf=False, show=False, start=None, stop=None):
        return ctxm.kendall_full_vector(self, N, cdf, show, start, stop)


# 8.1.10 Mann-Whitney 𝑈 distribution (under 𝐻0), pmf vector

    def mann_whitney_u_pmf_vector(self, m, n):
        return ctxm.mann_whitney_u_pmf_vector(self, m, n)


# 8.1.11 Mann-Whitney 𝑈 distribution (under Lehmann alternatives), pmf vector

    def mannwhitney_u_lehmann_pmf_vector(self, m, n):
        return ctxm.mannwhitney_u_lehmann_pmf_vector(self, m, n)


# 8.1.12 Mann-Whitney 𝑈 distribution (under Milton alternatives), pmf vector

    def mannwhitney_u_milton_pmf_vector(self, m, n):
        return ctxm.mannwhitney_u_milton_pmf_vector(self, m, n)


# 8.1.13 Jonckheere-Terpsta 𝑆 distribution (under 𝐻0), pmf vector

    def jterpsta_s_pmf_vector(self, k, n):
        return ctxm.jterpsta_s_pmf_vector(self, k, n)


# 8.1.14 Spearman 𝜌 distribution (under 𝐻0), pmf vector

    def spearman_rho_pmf_vector(self, k, Order):
        return ctxm.spearman_rho_pmf_vector(self, k, Order)


# 8.1.15 Page 𝐿 distribution (under 𝐻0), pmf vector

    def page_l_pmf_vector(self, k, n):
        return ctxm.page_l_pmf_vector(self, k, n)


# 8.1.16 Quade 𝐿 distribution (under 𝐻0), pmf vector

    def quade_l_pmf_vector(self, k, n):
        return ctxm.quade_l_pmf_vector(self, k, n)


# 8.1.17 Cochran 𝑆 distribution (under 𝐻0), pmf vector

    def cochran_s_pmf_vector(self, m, n):
        return ctxm.cochran_s_pmf_vector(self, m, n)


# 8.1.18 Friedman 𝑆 distribution (under 𝐻0), pmf vector

    def friedman_s_pmf_vector(self, m, n):
        return ctxm.friedman_s_pmf_vector(self, m, n)


# 8.1.19 Quade 𝑆 distribution (under 𝐻0), pmf vector

    def quade_s_pmf_vector(self, m, n):
        return ctxm.quade_s_pmf_vector(self, m, n)


# 8.1.20 Kruskal-Wallis 𝐻 distribution (under 𝐻0), pmf vector

    def kruskal_wallis_h_pmf_vector(self, m, n):
        return ctxm.kruskal_wallis_h_pmf_vector(self, m, n)


# %%% 8.2 Finite sums algorithms for selected distributions


# 8.2.1 Central 𝜒2 distribution, cdf (integer degrees of freedom)

    def int_df_chi_squared_cdf(self, x, nu, cdf=True):
        if cdf:
            return ctxm.int_df_chi_squared_cdf(self, x, nu)
        else:
            return 1-ctxm.int_df_chi_squared_cdf(self, x, nu)


# 8.2.2 Central Student 𝑡 distribution, cdf (integer degrees of freedom)

    def int_df_student_t_cdf(self, x, nu, cdf=True):
        if cdf:
            return ctxm.int_df_student_t_cdf(self, x, nu)
        else:
            return 1-ctxm.int_df_student_t_cdf(self, x, nu)


# 8.2.3 Central Fisher 𝐹 distribution, cdf (integer degrees of freedom)

    def int_df_fisher_f_cdf(self, x, m, n, cdf=True):
        if cdf:
            return ctxm.int_df_fisher_f_cdf(self, x, m, n)
        else:
            return 1-ctxm.int_df_fisher_f_cdf(self, x, m, n)


# 8.2.4 Central Beta distribution, cdf (2𝑎 an integer, 2𝑏 an integer)

    def int_df_beta_cdf(self, x, a, b, cdf=True):
        if cdf:
            return ctxm.int_df_beta_cdf(self, x, a, b)
        else:
            return 1-ctxm.int_df_beta_cdf(self, x, a, b)


# 8.2.5 Noncentral 𝜒2 distribution, cdf (integer degrees of freedom)

    def int_df_chi_squared_nc_cdf(self, x, nu, nc, cdf=True):
        if cdf:
            return ctxm.int_df_chi_squared_nc_cdf(self, x, nu, nc)
        else:
            return 1-ctxm.int_df_chi_squared_nc_cdf(self, x, nu, nc)


# 8.2.6 Noncentral Student 𝑡 distribution, cdf (integer degrees of freedom)

    def int_df_student_t_nc_cdf(self, x, nu, nc, cdf=True):
        if cdf:
            return ctxm.int_df_student_t_nc_cdf(self, nu, x, nc)
        else:
            return 1-ctxm.int_df_student_t_nc_cdf(self, nu, x, nc)


# 8.2.7 Noncentral Fisher 𝐹 distribution, cdf (𝑚 an even integer)

    def int_df_fisher_f_nc_cdf(self, x, nu1, nu2, nc, cdf=True):
        if cdf:
            return ctxm.int_df_fisher_f_nc_cdf(self, x, nu1, nu2, nc)
        else:
            return 1-ctxm.int_df_fisher_f_nc_cdf(self, x, nu1, nu2, nc)


# 8.2.8 Noncentral Beta distribution, cdf (𝑏 an integer)

    def int_df_beta_nc_cdf(self, x, a, b, nc, cdf=True):
        if cdf:
            return ctxm.int_df_beta_nc_cdf(self, x, a, b, nc)
        else:
            return 1-ctxm.int_df_beta_nc_cdf(self, x, a, b, nc)


# 8.2.9 Pearson’s 𝜌 distribution, pdf (integer N)

    def int_df_pearson_rho_pdf(self, r, N, rho):
        return ctxm.int_df_pearson_rho_cdf(self, r, N, rho,)


# 8.2.10 Pearson’s 𝜌 distribution, cdf (integer N)

    def int_df_pearson_rho_cdf(self, r, N, rho, cdf=True):
        if cdf:
            return ctxm.int_df_pearson_rho_cdf(self, r, N, rho,)
        else:
            return 1-ctxm.int_df_pearson_rho_cdf(self, r, N, rho,)


# 8.2.11 Fisher’s 𝑅2 distribution, cdf (finite sum for odd 𝑁 − 𝑝)

    def int_df_rsquare_gurland_nc_cdf(self, ctx, x, p, N, Rho2, cdf=True):
        if cdf:
            return ctxm.int_df_rsquare_gurland_nc_cdf(self, ctx, x, p, N, Rho2)
        else:
            return 1-ctxm.int_df_rsquare_gurland_nc_cdf(self, ctx, x, p, N, Rho2)


# %%% 8.3 Infinite sums algorithms for selected functions and distributions


# 8.3.1 Incomplete gamma function, continued fractions (Peizer)

    def real_gamma_p_q_peizer(self, a, x):
        return ctxm.real_gamma_p_q_peizer(self, a, x)


# 8.3.2 Incomplete gamma function, asymptotic expansion (Paris)

    def real_gamma_p_q_paris(self, a, x):
        return ctxm.real_gamma_p_q_paris(self, a, x)


# 8.3.3 Incomplete beta function, continued fractions (Peizer)

    def real_betadis_peizer(self, a, b, q, p):
        return ctxm.real_betadis_peizer(self, a, b, q, p)


# 8.3.4 Noncentral 𝜒2 distribution, pdf, cdf and sf (Boost)

    def chi_squared_nc_boost(self, x, n, lambda1, cdf=True, **options):
        return ctxm.chi_squared_nc_boost(self, x, n, lambda1, cdf)


# 8.3.5 Noncentral Student 𝑡 distribution, pdf, cdf and sf (Boost)

    def student_t_nc_boost(self, x, nu, delta, cdf=True, **options):
        return ctxm.student_t_nc_boost(self, x, nu, delta, cdf=True)


# 8.3.6 Noncentral Beta distribution, pdf, cdf and sf (Boost)

    def beta_nc_boost(self, x, a, b, lambda1):
        return ctxm.beta_nc_boost(self, x, a, b, lambda1)


# 8.3.7 Pearson’s 𝜌 distribution, cdf and sf (Hotelling’s series)

    def pearson_rho_hotelling_cdf(self, r, N, rho):
        return ctxm.pearson_rho_hotelling_cdf(self, r, N, rho)


# 8.3.8 Pearson’s 𝜌 distribution, cdf and sf (Guenther’s series)

    def pearson_rho_guenther_cdf(self, r, N, rho):
        return ctxm.pearson_rho_guenther_cdf(self, r, N, rho)


# 8.3.9 Fisher’s 𝑅2 distribution, pdf (Boost, Benton)

    def fisher_r2_boost_pdf(self, x, p, N, rho2, **options):
        return ctxm.fisher_r2_boost_pdf(self, x, p, N, rho2)


# 8.3.10 Fisher’s 𝑅2 distribution, cdf and sf (Boost, Benton)

    def fisher_r2_boost_cdf(self, x, p, N, rho2, **options):
        return ctxm.fisher_r2_boost_cdf(self, x, p, N, rho2)


# %%% 8.4 Verified numerical integration


# 8.4.2 Error function

    def real_quad_erf(self, x):
        return ctxm.real_quad_erf(self, x)


# 8.4.3 Lower non-normalised incomplete gamma function,

    def real_quad_gamma_lower(self, a, x):
        return ctxm.real_quad_gamma_lower(self, a, x)


# 8.4.4 Real upper non-normalised incomplete gamma function,

    def real_quad_gamma_upper(self, a, x):
        return ctxm.real_quad_gamma_upper(self, a, x)


# 8.4.5 Normalised incomplete beta function,

    def real_quad_ibeta(self, a, b, x):
        return ctxm.real_quad_ibeta(self, a, b, x)


# 8.4.6 Non-central chi-square cdf and sf (Chow)

    def chi_squared_nc_quad_cdf(self, n, x, l):
        return ctxm.chi_squared_nc_quad_cdf(self, n, x, l)


# 8.4.7 Marcum 𝑄 function

    def marcumq_quad(self, a, b):
        b = self.t(b)
        a = self.t(a)
        res = ctxm.marcumq_quad(self, a, b)
        return res


# 8.4.8 Owen’s 𝑇 function

    def owent(self, h, a):
        h = self.t(h)
        a = self.t(a)
        res = ctxm.owent_quad(self, h, a)
        return res


# %%% 8.5 Numerical Fourier transform and its inverse: continuous distributions


# 8.5.1 Central Chi-square: pdf, cdf, sf

    def chi_squared_gp(self):
        return ctxm.chi_squared_gp(self)


# 8.5.2 Wilks’ Lambda distribution: pdf, cdf and sf

    def wilks_lambda_gp(self):
        return ctxm.wilks_lambda_gp(self)


# 8.5.3 Distribution of the product of independent beta variates: pdf, cdf and sf

    def log_beta_prod_gp(self):
        return ctxm.log_beta_prod_gp(self)


# 8.5.4 Box-Davis distribution: pdf, cdf and sf

    def log_box_davis_gp(self):
        return ctxm.log_box_davis_gp(self)


# 8.5.5 Noncentral Chi-square: pdf, cdf, sf

    def chi_squared_nc_gp(self):
        return ctxm.chi_squared_nc_gp(self)


# 8.5.6 Non-central Beta distribution: pdf, cdf and sf

    def log1mbeta_nc_gp(self):
        return ctxm.log1mbeta_nc_gp(self)


# 8.5.7 Fisher’s 𝑅2 distribution: pdf, cdf and sf

    def fisher_log1mr2_gp(self):
        return ctxm.fisher_log1mr2_gp(self)


# 8.5.8 Noncentral Wilks’ Λ distribution: MANOVA, pdf, cdf and sf

    def wilks_lambda_glm_gp(self):
        return ctxm.wilks_lambda_glm_gp(self)


# 8.5.9 Noncentral Wilks’ Λ distribution: Independence, pdf, cdf and sf

    def wilks_lambda_ind_gp(self):
        return ctxm.wilks_lambda_ind_gp(self)


# %%% 8.6 Numerical Fourier transform and its inverse: discrete distributions


# 8.6.1 Binomial distribution: pmf, cdf, sf

    def binomial_ft(self):
        return ctxm.binomial_ft(self)


# 8.6.2 Wilcoxon distribution: pmf, cdf, sf

    def wilcoxon_ft(self):
        return ctxm.wilcoxon_ft(self)


# %% 9 Asymptotic expansions

# %%% 9.1 Edgeworth and Cornish-Fisher expansions: continuous distributions


#   9.1.1 Edgeworth expansion: general approximation to the pdf, cdf and sf

    def edgeworth(self, x, order, kappa):
        return ctxm.edgeworth(self, x, order, kappa)


#   9.1.2 Cornish-Fisher expansion: general approximation to the qtf and isf

    def cornish_fisher(self, LeftTail, RightTail, kappa, nord):
        result = ctxm.cornish_fisher(self, LeftTail, RightTail, kappa, nord)
        return result

##    def CalcCornish(self, LeftTail, RightTail, mean, sigma, kappa, nord):
##        result = ctxm.CalcCornish(
##            self, LeftTail, RightTail, mean, sigma, kappa, nord)
##        return result


#   9.1.3 Central Chi-square

    def chi_squared_ecf(self, x, n, order, verbose):
        return ctxm.chi_squared_ecf(self, x, n, order, verbose)


#   9.1.4 Chi-squared distribution: qtf and isf

    def chi_squared_ecf_inv(self, L1, R1, n, order, verbose):
        return ctxm.chi_squared_ecf_inv(self, L1, R1, n, order, verbose)

    def chi_squared_cumulants(self, k, df):
        return ctxm.chi_squared_cumulants(self, k, df)


#  9.1.5 Distribution of the logarithm of a 𝜒2 random variable: pdf, cdf and sf

    def logrv_chisquared_ecf(self):
        return ctxm.logrv_chisquared_ecf(self)

#  9.1.6 Distribution of the logarithm of a 𝜒2 random variable: qtf and isf
    def logrv_chisquared_ecf_inv(self):
        return ctxm.logrv_chisquared_ecf_inv(self)


#  9.1.7 Fisher 𝑧 distribution: pdf, cdf and sf

    def fisher_z_ecf(self):
        return ctxm.fisher_z_ecf(self)

#  9.1.8 Fisher 𝑧 distribution: qtf and isf
    def fisher_z_ecf_inv(self):
        return ctxm.fisher_z_ecf_inv(self)


#  9.1.9 Distribution of the negative logarithm of a beta variable: pdf, cdf and sf

    def logrv_beta_ecf_pdf(self):
        return ctxm.logrv_beta_ecf_pdf(self)

#  9.1.10 Distribution of the negative logarithm of a beta variable: qtf and isf
    def logrv_beta_ecf_qtf(self):
        return ctxm.logrv_beta_ecf_qtf(self)


#  9.1.11 Wilks’ Lambda distribution: pdf, cdf and sf

    def wilks_lambda_ecf(self):
        return ctxm.wilks_lambda_ecf(self)

#  9.1.12 Wilks’ Lambda distribution: qtf and isf
    def wilks_lambda_ecf_inv(self):
        return ctxm.wilks_lambda_ecf_inv(self)


#  9.1.13 Pillai’s 𝑉 distribution: pdf, cdf and sf

    def pillai_v_ecf(self):
        return ctxm.pillai_v_ecf(self)

#  9.1.14 Pillai’s 𝑉 distribution: qtf and isf
    def pillai_v_ecf_inv(self):
        return ctxm.pillai_v_ecf_inv(self)

    def pillai_v_moments(self, k, p, n1, n2):
        return ctxm.pillai_v_moments(self, k, p, n1, n2)


#  9.1.15 Hotelling’s 𝑇2 distribution: pdf, cdf and sf

    def hotelling_t2_ecf(self):
        return ctxm.hotelling_t2_ecf(self)

#  9.1.16 Hotelling’s 𝑇2 distribution: qtf and isf
    def hotelling_t2_ecf_inv(self):
        return ctxm.hotelling_t2_ecf_inv(self)

    def hotelling_t2_moments(self, k, p, n1, n2):
        return ctxm.hotelling_t2_moments(self, k, p, n1, n2)


#  9.1.17 Distribution of the product of independent beta variates: pdf, cdf and sf

    def beta_product_ecf(self):
        return ctxm.beta_product_ecf(self)

#  9.1.18 Distribution of the product of independent beta variates: qtf and isf
    def beta_product_ecf_inv(self):
        return ctxm.beta_product_ecf_inv(self)


#  9.1.19 Box-Davis distribution (covariance matrices): pdf, cdf and sf

    def box_davis_ecf(self):
        return ctxm.box_davis_ecf(self)

#  9.1.20 Box-Davis distribution (covariance matrices): qtf and isf
    def box_davis_ecf_inv(self):
        return ctxm.box_davis_ecf_inv(self)


#  9.1.21 Noncentral chi-squared distribution: pdf, cdf and sf

    def chi_squared_nc_ecf(self):
        return ctxm.chi_squared_nc_ecf(self)

#  9.1.22 Noncentral chi-squared distribution: qtf and isf
    def chi_squared_nc_ecf_inv(self):
        return ctxm.chi_squared_nc_ecf_inv(self)


#  9.1.23 Noncentral 𝑡-distribution: pdf, cdf and sf

    def student_t_nc_ecf(self):
        return ctxm.student_t_nc_ecf(self)

#  9.1.24 Noncentral 𝑡-distribution: qtf and isf
    def student_t_nc_ecf_inv(self):
        return ctxm.student_t_nc_ecf_inv(self)


#  9.1.25 Noncentral 𝐹-distribution: pdf, cdf and sf

    def fisher_f_nc_ecf(self):
        return ctxm.fisher_f_nc_ecf(self)

#  9.1.26 Noncentral 𝐹-distribution: qtf and isf
    def fisher_f_nc_ecf_inv(self):
        return ctxm.fisher_f_nc_ecf_inv(self)

    def fisher_f_nc_moments(self, k, n1, n2, lambda1):
        return ctxm.fisher_f_nc_moments(self, k, n1, n2, lambda1)


#  9.1.27 Doubly noncentral 𝑡-distribution: pdf, cdf and sf

    def student_t_nc2_ecf(self):
        return ctxm.student_t_nc2_ecf(self)

#  9.1.28 Doubly noncentral 𝑡-distribution: qtf and isf
    def student_t_nc2_ecf_inv(self):
        return ctxm.student_t_nc2_ecf_inv(self)

    def student_t_nc2_moments(self, k, n, delta, theta):
        return ctxm.student_t_nc2_moments(self, k, n, delta, theta)


#  9.1.29 Doubly noncentral 𝐹-distribution: pdf, cdf and sf

    def fisher_f_nc2_ecf(self):
        return ctxm.fisher_f_nc2_ecf(self)

#  9.1.30 Doubly noncentral 𝐹-distribution: qtf and isf
    def fisher_f_nc2_ecf_inv(self):
        return ctxm.fisher_f_nc2_ecf_inv(self)

    def fisher_f_nc2_moments(self, k, n1, n2, lambda1, lambda2):
        return ctxm.fisher_f_nc2_moments(self, k, n1, n2, lambda1, lambda2)


# %%% 9.2 Edgeworth and Cornish-Fisher expansions: discrete (“lattice”) distributions

#   9.2.1 The Sheppard correction

    def sheppard_correction(self, kappa, show=False):
        return ctxm.sheppard_correction(self, kappa, show)


#   9.2.2 Poisson distribution: pdf, cdf and sf

    def poisson_ecf(self):
        return ctxm.poisson_ecf(self)

#   9.2.3 Poisson distribution: qtf and isf
    def poisson_ecf_inv(self):
        return ctxm.poisson_ecf_inv(self)

    def poisson_cumulants(self, mu, maxcum):
        return ctxm.poisson_cumulants(self, mu, maxcum)


#   9.2.4 Binomial distribution: pdf, cdf and sf

    def binomial_ecf(self):
        return ctxm.binomial_ecf(self)

#   9.2.5 Binomial distribution: qtf and isf
    def binomial_ecf_inv(self):
        return ctxm.binomial_ecf_inv(self)

    def binomial_cumulants(self, n, p, rmax):
        return ctxm.binomial_cumulants(self, n, p, rmax)


#   9.2.6 Negative binomial distribution: pdf, cdf and sf

    def negbinom_ecf(self):
        return ctxm.negbinom_ecf(self)

#   9.2.7 Negative binomial distribution: qtf and isf
    def negbinom_ecf_inv(self):
        return ctxm.negbinom_ecf_inv(self)

    def negbinom_cumulants(self, r, p, jmax):
        return ctxm.negbinom_cumulants(self, r, p, jmax)


#   9.2.8 Hypergeometric distribution: pdf, cdf and sf

    def hypergeo_ecf(self):
        return ctxm.hypergeo_ecf(self)

#   9.2.9 Hypergeometric distribution: qtf and isf
    def hypergeo_ecf_inv(self):
        return ctxm.hypergeo_ecf_inv(self)

    def hypergeo_rawmoments(self, M, n, NN, rmax):
        return ctxm.hypergeo_rawmoments(self, M, n, NN, rmax)

    def hypergeo_cumulants(self, M, n, NN, rmax):
        return ctxm.hypergeo_cumulants(self, M, n, NN, rmax)


#   9.2.10 Wilcoxon Signed Rank distribution: pdf, cdf and sf

    def wilcoxon_ecf(self, x, N, order):
        return ctxm.wilcoxon_ecf(self, x, N, order)

#   9.2.11 Wilcoxon Signed Rank distribution: qtf and isf
    def wilcoxon_ecf_inv(self, L1, R1, N, order):
        return ctxm.wilcoxon_ecf_inv(self, L1, R1, N, order)

    def wilcoxon_cumulants(self, n, maxcum):
        return ctxm.wilcoxon_cumulants(self, n, maxcum)


#   9.2.12 Kendall’s 𝑆 (or 𝜏 ) distribution: pdf, cdf and sf

    def kendall_ecf(self, x, N, order):
        return ctxm.kendall_ecf(self, x, N, order)

#   9.2.13 Kendall’s 𝑆 (or 𝜏 ) distribution: qtf and isf
    def kendall_ecf_inv(self, L1, R1, N, order):
        return ctxm.kendall_ecf_inv(self, L1, R1, N, order)

    def kendall_cumulants(self, n, maxcum):
        return ctxm.kendall_cumulants(self, n, maxcum)


#   9.2.14 Mann-Whitney 𝑈 distribution: pdf, cdf and sf

    def mannwhitney_ecf(self):
        return ctxm.mannwhitney_ecf(self)

#   9.2.15 Mann-Whitney 𝑈 distribution: qtf and isf
    def mannwhitney_ecf_inv(self):
        return ctxm.mannwhitney_ecf_inv(self)


#   9.2.16 Jonckheere-Terpsta 𝑆 distribution: pdf, cdf and sf

    def jterpsta_ecf(self):
        return ctxm.jterpsta_ecf(self)

#   9.2.17 Jonckheere-Terpsta 𝑆 distribution: qtf and isf
    def jterpsta_ecf_inv(self):
        return ctxm.jterpsta_ecf_inv(self)

##    def TerpstaCum(self, k, n, maxcum):
##        return ctxm.TerpstaCum(self, k, n, maxcum)


#   9.2.18 Page 𝐿 distribution: pdf, cdf and sf

    def page_ecf(self):
        return ctxm.page_ecf(self)

#   9.2.19 Page 𝐿 distribution: qtf and isf
    def page_ecf_inv(self):
        return ctxm.page_ecf_inv(self)


# %%%  9.3 Luggannini-Rice and Jensen saddle point expansions: continuous distributions


#   9.3.1 Luggannini-Rice expansion: general approximation to the pdf, cdf, and sf

    def lugannani_rice(self, order, kderiv, s, verbose=True):
        return ctxm.lugannani_rice(self, order, kderiv, s, verbose)


#   9.3.2a jensen expansion: general approximation to the qtf and isf

    def jensen(self, kderiv, s):
        return ctxm.jensen(self, kderiv, s)


#   9.3.2b jensen expansion: general approximation to the qtf and isf

    def jensen_inverse(self, n0, lambda0_, za_):
        return ctxm.jensen_inverse(self, n0, lambda0_, za_)

##    def JensenDemo(self):
##        return ctxm.JensenDemo(self)


#   9.3.3 Central Chi-square: pdf, cdf, sf

    def chi_squared_spa(self):
        return ctxm.chi_squared_spa(self)

#   9.3.4 Central Chi-square: qtf, isf
    def chi_squared_spa_inv(self):
        return ctxm.chi_squared_spa_inv(self)


#   9.3.5 Fisher 𝑧 distribution: pdf, cdf, sf

    def fisher_z_spa(self):
        return ctxm.fisher_z_spa(self)

#   9.3.6 Fisher 𝑧 distribution: qtf, isf
    def fisher_z_spa_inv(self):
        return ctxm.fisher_z_spa_inv(self)


#   9.3.7 Noncentral Chi-square: pdf, cdf, sf

    def chi_squared_nc_spa(self, x0, n0, lambda0_, Order=10, verbose=False):
        return ctxm.chi_squared_nc_spa(self, x0, n0, lambda0_, Order, verbose)


#   9.3.8 Noncentral Chi-square: qtf, isf

    def chi_squared_nc_spa_inv(self):
        return ctxm.chi_squared_nc_spa_inv(self)

##    def CdisnJensen(self, x0, n0, lambda0_, Order=10, verbose=False):
##        return ctxm.CdisnJensen(self, x0, n0, lambda0_)


#  9.3.9 Doubly Non-central Fisher F

    def fisher_f_nc2_spa(self, x, n1, n2, lambda1, lambda2):
        return ctxm.fisher_f_nc2_spa(self, x, n1, n2, lambda1, lambda2)


#  9.3.10 Doubly Non-central Fisher F: qtf, isf

    def fisher_f_nc2_spa_inv(self):
        return ctxm.fisher_f_nc2_spa_inv(self)

##    def FdisnJensen(self, N1, n2, F, t1, t2):
##        return ctxm.FdisnJensen(self, N1, n2, F, t1, t2)


#  9.3.11 Wilks’ Λ distribution, pdf, cdf, sf

    def wilks_lambda_spa(self):
        return ctxm.wilks_lambda_spa(self)

#  9.3.12 Wilks’ Λ distribution, cdf and sf
    def wilks_lambda_spa_inv(self):
        return ctxm.wilks_lambda_spa_inv(self)


#  9.3.13 Distribution of the product of independent beta variables, pdf, cdf, sf

    def beta_prod_spa(self):
        return ctxm.beta_prod_spa(self)

#  9.3.14 Distribution of the product of independent beta variables : qtf, isf
    def beta_prod_spa_inv(self):
        return ctxm.beta_prod_spa_inv(self)


#  9.3.15 Box distribution: pdf, cdf, sf

    def box_spa(self):
        return ctxm.box_spa(self)

#  9.3.16 Box distribution : qtf, isf
    def box_spa_inv(self):
        return ctxm.box_spa_inv(self)


#  9.3.17 Non-central Beta distribution: pdf, cdf, sf

    def beta_nc_spa(self):
        return ctxm.beta_nc_spa(self)

#  9.3.18 Non-central Beta distribution : qtf, isf
    def beta_nc_spa_inv(self):
        return ctxm.beta_nc_spa_inv(self)


#  9.3.19 Fisher’s 𝑅2 distribution: pdf, cdf, sf

    def fisher_r2_spa(self):
        return ctxm.fisher_r2_spa(self)

#  9.3.20 Fisher’s 𝑅2 distribution : qtf, isf
    def fisher_r2_spa_inv(self):
        return ctxm.fisher_r2_spa_inv(self)


#  9.3.21 Noncentral Wilks’ Λ distribution: MANOVA, pdf, cdf, sf

    def wilks_lambda_glm_spa(self):
        return ctxm.wilks_lambda_glm_spa(self)

#  9.3.22 Noncentral Wilks’ Λ distribution: MANOVA, qtf, isf
    def wilks_lambda_glm_inv(self):
        return ctxm.wilks_lambda_glm_inv(self)


#  9.3.23 Noncentral Wilks’ Λ distribution: Independence, pdf, cdf, sf

    def wilks_lambda_ind_spa(self):
        return ctxm.wilks_lambda_ind_spa(self)

#  9.3.24 Noncentral Wilks’ Λ distribution: Independence, : qtf, isf
    def wilks_lambda_ind_spa_inv(self):
        return ctxm.wilks_lambda_ind_spa_inv(self)


# %%% 9.4 Luggannini-Rice and Jensen saddle point expansions: discrete (“lattice”) distributions


#  9.4.1 The Sheppard correction

    def sheppard_per_cgf(self):
        return ctxm.sheppard_per_cgf(self)


#  9.4.2 Poisson distribution: pdf, cdf, sf

    def poisson_spa(self):
        return ctxm.poisson_spa(self)

#  9.4.3 Poisson distribution: qtf, isf
    def poisson_spa_inv(self):
        return ctxm.poisson_spa_inv(self)


#  9.4.4 Binomial distribution: pdf, cdf and sf

    def binomial_spa(self):
        return ctxm.binomial_spa(self)

#  9.4.5 Binomial distribution: qtf and isf
    def binomial_spa_inv(self):
        return ctxm.binomial_spa_inv(self)

    def binomial_kderiv(self, order, t, n, p):
        return ctxm.binomial_kderiv(self, order, t, n, p)


#  9.4.6 Negative binomial distribution: pdf, cdf and sf

    def negbinom_spa(self):
        return ctxm.negbinom_spa(self)

#  9.4.7 Negative binomial distribution: qtf and isf
    def negbinom_spa_inv(self):
        return ctxm.negbinom_spa_inv(self)

    def negbinomial_kderiv(self, order, t, r, p):
        return ctxm.negbinomial_kderiv(self, order, t, r, p)


#  9.4.8 Hypergeometric distribution: pdf, cdf and sf

    def hypergeo_spa(self):
        return ctxm.hypergeo_spa(self)

#  9.4.9 Hypergeometric distribution: qtf and isf
    def hypergeo_spa_inv(self):
        return ctxm.hypergeo_spa_inv(self)


#  9.4.10 Wilcoxon distribution: pdf, cdf, sf

    def wilcoxon_spa(self):
        return ctxm.wilcoxon_spa(self)

#  9.4.11 Wilcoxon distribution: qtf, isf
    def wilcoxon_spa_inv(self):
        return ctxm.wilcoxon_spa_inv(self)


#  9.4.12 Mann-Whitney’s U distribution: pdf, cdf, sf

    def mannwhitney_spa(self):
        return ctxm.mannwhitney_spa(self)

#  9.4.13 Mann-Whitney’s U distribution: qtf, isf
    def mannwhitney_spa_inv(self):
        return ctxm.mannwhitney_spa_inv(self)


#  9.4.14 Kendall’s Tau distribution: pdf, cdf, sf

    def kendall_tau_spa(self):
        return ctxm.kendall_tau_spa(self)

#  9.4.15 Kendall’s Tau distribution: qtf, isf
    def kendall_tau_spa_inv(self):
        return ctxm.kendall_tau_spa_inv(self)


#  9.4.16 Jonckheere-Terpsta 𝑆 distribution: pdf, cdf, sf

    def jterpsta_spa(self):
        return ctxm.jterpsta_spa(self)

#  9.4.17 Jonckheere-Terpsta 𝑆 distribution: qtf, isf
    def jterpsta_spa_inv(self):
        return ctxm.jterpsta_spa_inv(self)


#  9.4.18 Page 𝐿 distribution: pdf, cdf, sf

    def page_spa(self):
        return ctxm.page_spa(self)

#  9.4.19 Page 𝐿 distribution: qtf, isf
    def page_spa_inv(self):
        return ctxm.page_spa_inv(self)


# %%%  9.5 Box-Davis expansions and their inverses


#  9.5.1 Box-Davis expansion: general approximation to the pdf, cdf and sf

    def box_davis_expansion(self, x, f, rho, omega):
        return ctxm.box_davis_expansion(self, x, f, rho, omega)

#  9.5.2 Box-Davis expansion: general approximation to the qtf and isf
    def box_davis_expansion_inv(self, q, f, rho, omega):
        return ctxm.box_davis_expansion_inv(self, q, f, rho, omega)

##    def NewTestWilksUArb(self):
##        result = ctxm.NewTestWilksUArb(self)
##        return result


#  9.5.3 Wilks’ Lambda distribution: pdf, cdf and sf

    def wilks_lambda_bd(self, x, f, rho, omega):
        return ctxm.wilks_lambda_bd(self, x, f, rho, omega)

#  9.5.4 Wilks’ Lambda distribution: qtf and isf
    def wilks_lambda_bd_inv(self, q, f, rho, omega):
        return ctxm.wilks_lambda_bd_inv(self, q, f, rho, omega)


#  9.5.5 Distribution of the product of independent beta variates: pdf, cdf and sf

    def beta_product_bd(self, x, f, rho, omega):
        return ctxm.beta_product_bd(self, x, f, rho, omega)

# 9.5.6 Distribution of the product of independent beta variates: qtf and isf
    def beta_product_bd_inv(self, q, f, rho, omega):
        return ctxm.beta_product_bd_inv(self, q, f, rho, omega)


#  9.5.7 Distribution of Box’s test of equality of k covariance matrices, unequal sample sizes: pdf, cdf and sf

    def box_cov_bd(self, x, f, rho, omega):
        return ctxm.box_cov_bd(self, x, f, rho, omega)

#  9.5.8 Distribution of Box’s test of equality of k covariance matrices, unequal sample sizes: qtf and isf
    def box_cov_bd_inv(self, q, f, rho, omega):
        return ctxm.box_cov_bd_inv(self, q, f, rho, omega)


#  9.5.9 Distribution of Box’s test of equality of k covariance matrices, unequal sample sizes: pdf, cdf and sf

    def box_means_cov_bd(self, x, f, rho, omega):
        return ctxm.box_means_cov_bd(self, x, f, rho, omega)

#  9.5.10 Distribution of Box’s test of equality of k covariance matrices, unequal sample sizes: qtf and isf
    def box_means_cov_bd_inv(self, q, f, rho, omega):
        return ctxm.box_means_cov_bd_inv(self, q, f, rho, omega)


#  9.5.11 Distribution of the modified likelihood ratio test (LRT) for a given covariance matrix: pdf, cdf and sf

    def lrt_vc0_bd(self, x, f, rho, omega):
        return ctxm.lrt_vc0_bd(self, x, f, rho, omega)

#  9.5.12 Distribution of the modified likelihood ratio test (LRT) for a given covariance matrix: qtf and isf
    def lrt_vc0_bd_inv(self, q, f, rho, omega):
        return ctxm.lrt_vc0_bd_inv(self, q, f, rho, omega)


#  9.5.13 Distribution of the modified likelihood ratio test (LRT) for a given covariance matrix and mean: pdf, cdf and sf

    def lrt_x0_vc0_bd(self, x, f, rho, omega):
        return ctxm.lrt_x0_vc0_bd(self, x, f, rho, omega)

#  9.5.14 Distribution of the modified likelihood ratio test (LRT) for a given covariance matrix and mean: qtf and isf
    def lrt_x0_vc0_bd_inv(self, q, f, rho, omega):
        return ctxm.lrt_x0_vc0_bd_inv(self, q, f, rho, omega)


#  9.5.15 Pillai’s 𝑉 distribution: pdf, cdf and sf

    def pillai_v_bd(self, x, f, rho, omega):
        return ctxm.pillai_v_bd(self, x, f, rho, omega)

#  9.5.16 Pillai’s 𝑉 distribution: qtf and isf
    def pillai_v_bd_inv(self, q, f, rho, omega):
        return ctxm.pillai_v_bd_inv(self, q, f, rho, omega)


#  9.5.17 Hotelling’s 𝑇2 distribution: pdf, cdf and sf

    def hotelling_t2_bd(self, x, f, rho, omega):
        return ctxm.hotelling_t2_bd(self, x, f, rho, omega)

#  9.5.18 Hotelling’s 𝑇2 distribution: qtf and isf
    def hotelling_t2_bd_inv(self, q, f, rho, omega):
        return ctxm.hotelling_t2_bd_inv(self, q, f, rho, omega)


# %% 10 Fast approximations, without error estimates

# %%%  10.1 Approximations based on the normal distribution


# 10.1.1 Non-central chi-squared distribution: cdf and sf (Penev)


    def chi_squared_nc_penev_cdf(self, x, nu, nc):
        # def cdisn_penev(self, x, nu, nc):
        x = self.t(x)
        nu = self.t(nu)
        nc = self.t(nc)
        res = ctxm.cdisn_penev(self, x, nu, nc)
        return res


# 10.1.2 (Non-central) chi-squared distribution: qtf and isf (Canal)


    def chi_squared_nc_canal_qtf(self, L, R, n):
        # def cdisx_approx(self, L, R, n):
        L = self.t(L)
        R = self.t(R)
        n = self.t(n)
        res = ctxm.cdisx_approx(self, L, R, n)
        return res


# 10.1.3 Gamma distribution: qtf and isf (Canal)


    def gamma_canal_qtf(self, L, R, a):
        # def gammainv_approx(self, L, R, a):
        L = self.t(L)
        R = self.t(R)
        a = self.t(a)
        res = ctxm.gammainv_approx(self, L, R, a)
        return res


# 10.1.4 F distribution: qtf and isf (Davis)

    def fisher_f_davis_qtf(self, l, r, m, n):
        # def fdisx_approx(self, l, r, m, n):
        l = self.t(l)
        r = self.t(r)
        m = self.t(m)
        n = self.t(n)
        res = ctxm.fdisx_approx(self, l, r, m, n)
        return res


# 10.1.5 Beta distribution: qtf and isf (Davis)

    def beta_davis_qtf(self, l, r, a, b):
        # def betadisx_approx(self, l, r, a, b):
        l = self.t(l)
        r = self.t(r)
        a = self.t(a)
        b = self.t(b)
        res = ctxm.fdisx_approx(self, l, r, a, b)
        return res


# 10.1.6 Pearson’s rho distribution: pdf (Winterbottom)

    def pearson_rho_winterbottom_pdf(self):
        return ctxm.pearson_rho_winterbottom_pdf(self)


# 10.1.7 Pearson’s rho distribution: cdf and sf (Winterbottom)

    def pearson_rho_wb_cdf(self, N, r, rho):
        '''Returns Pearson’s rho distribution: cdf and sf (Winterbottom)'''
        return ctxm.pearson_rho_wb_cdf(self, N, r, rho)

##    def Rhodis_DH(self, N, r, rho):
##        # def Rhodis_DH(self, N, r, rho):
##        N = self.t(N)
##        r = self.t(r)
##        rho = self.t(rho)
##        res = ctxm.Rhodis_DH(self, N, r, rho)
##        return res


# 10.1.8 Pearson’s rho distribution: qtf and isf (Winterbottom)

    def pearson_rho_wb_qtf(self, l, r, n, rho):
        # def Rhodisx_W(self, l, r, n, rho):
        l = self.t(l)
        r = self.t(r)
        n = self.t(n)
        rho = self.t(rho)
        res = ctxm.Rhodisx_W(self, l, r, n, rho)
        return res


# 10.1.9 Pearson’s rho distribution: confidence limit for 𝜌 (Winterbottom)

    def pearson_rho_wb_cl(self, l, r, N, x):
        l = self.t(l)
        r = self.t(r)
        N = self.t(N)
        x = self.t(x)
        res = ctxm.Rhodisx_W(self, l, r, N, x)
        return res


# 10.1.10 Singly noncentral t: pdf (Broda)

    def student_t_nc_broda_pdf(self):
        return ctxm.student_t_nc_broda_pdf(self)


# 10.1.11 Singly noncentral t: cdf, sf (Broda)

    def student_t_nc_broda_cdf(self):
        return ctxm.student_t_nc_broda_cdf(self)

##    def TDistNC_Broda(self, n, x, mu):
##        L, R = ctxm.TDistDoublyNC_Broda_Combined(self, n, x, mu, 0)
##        return L, R


# 10.1.12 Singly noncentral t: qtf, isf (Harley)

    def student_t_nc_qtf_harley(self, alpha, df, delta):
        return ctxm.student_t_nc_qtf_harley(self, alpha, df, delta)


# 10.1.13 Singly noncentral t: confidence limit for 𝛿 (Akahira)

    def student_t_nc_akahira_cl(self, IsGLM, Df2, t, beta):
        return ctxm.student_t_nc_akahira_cl(self, IsGLM, Df2, t, beta)


# 10.1.14 Doubly noncentral t: cdf, sf (Broda)

    def student_t_nc2_broda_cdf(self):
        return ctxm.student_t_nc2_broda_cdf(self)

##    def TDistDoublyNC_Broda(self, n, x, mu, theta):
##        L, R = ctxm.TDistDoublyNC_Broda_Combined(self, n, x, mu, theta)
##        return L, R


# 10.1.15 Doubly noncentral t: qtf, isf (Broda)

    def student_t_nc2_broda_qtf(self):
        return ctxm.student_t_nc2_broda_qtf(self)


# 10.1.16 Spearman’s rho, first 8 cumulants

    def spearman_mu8(self, x, n, lambda1):
        return ctxm.spearman_mu8(self, x, n, lambda1)


# 10.1.17 Mann-Whitney U distribution: general alternatives specified by rank order probabilities

    def mannwhitney_nc_mu4(self, x, n, lambda1):
        return ctxm.mannwhitney_nc_mu4(self, x, n, lambda1)


# 10.1.18 First 4 moments of Kendalls 𝜏 in the general case

    def kendall_tau_nc_mu4(self, x, n, lambda1):
        return ctxm.kendall_tau_nc_mu4(self, x, n, lambda1)


# %%%  10.2 Approximations based on the chi-squared distribution


# 10.2.1 Non-Central chi-squared : cdf, sf (Patnaik)

    def chi_squared_nc_mu2_cdf(self, x, n, lambda1):
        return ctxm.chi_squared_nc_mu2_cdf(self, x, n, lambda1)


# 10.2.2 Non-Central chi-squared: qtf, isf (Patnaik)

    def chi_squared_nc_mu2_qtf(self, n, lambda1, LeftTail, RightTail):
        return ctxm.chi_squared_nc_mu2_qtf(self, n, lambda1, LeftTail, RightTail)


# 10.2.3 Non-Central chi-squared: confidence limit for 𝜆 (Winterbottom)

    def chi_squared_nc_wb_cl(self, F, alpha, Beta):
        return ctxm.chi_squared_nc_wb_cl(self, F, alpha, Beta)


# 10.2.4 Roy’s largest root 𝜃: pdf (Chiani)

    def roy_chiani_pdf(self, t1, p, n1, n2):
        return ctxm.roy_chiani_pdf(self, t1, p, n1, n2)


# 10.2.5 Roy’s largest root: cdf and sf (Chiani)

    def roy_chiani_cdf(self, t1, p, n1, n2):
        return ctxm.roy_chiani_cdf(self, t1, p, n1, n2)


# 10.2.6 Roy’s largest root: qtf and isf (Chiani)

    def roy_chiani_qtf(self, LeftTail, p, n1, n2):
        return ctxm.roy_chiani_qtf(self, LeftTail, p, n1, n2)


# %%%  10.3 Approximations based on the central F or beta distribution

# 10.3.1 Dunn-Šidák percentage points

    def dunn_sidak_qtf(self, LeftTail, RightTail, f1):
        return ctxm.dunn_sidak_qtf(self, LeftTail, RightTail, f1)


# 10.3.2 Singly non-central Fisher F distribution: cdf, sf (Patnaik)

    def fisher_f_nc_mu2_cdf(self, IsGLM, X, f1, f2, L):
        return ctxm.fisher_f_nc_mu2_cdf(self, IsGLM, X, f1, f2, L)


# 10.3.3 Singly non-central F distribution: qtf, isf (Patnaik)

    def fisher_f_nc_mu2_qtf(self, IsGLM, LeftTail, RightTail, f1, f2, L):
        return ctxm.fisher_f_nc_mu2_qtf(self, IsGLM, LeftTail, RightTail, f1, f2, L)


# 10.3.4 Singly non-central F: confidence interval for the noncentrality parameter 𝜆

    def fisher_f_nc_cl_(self, f1, f2,  X, l1, l2, LeftTail, RightTail):
        return ctxm.fisher_f_nc_cl_(self, f1, f2,  X, l1, l2, LeftTail, RightTail)


# 10.3.5 Doubly non-central F distribution: cdf, sf (Patnaik)

    def fisher_f_nc2_mu2_cdf(self, f1, f2,  X, l1, l2, LeftTail, RightTail):
        return ctxm.fisher_f_nc2_mu2_cdf(self, f1, f2,  X, l1, l2, LeftTail, RightTail)


# 10.3.6 Doubly non-central F distribution: qtf, isf (Patnaik)

    def fisher_f_nc2_mu2_qtf(self, LeftTail, RightTail, f1, f2, l1, l2):
        return ctxm.fisher_f_nc2_mu2_qtf(self, LeftTail, RightTail, f1, f2, l1, l2)


# 10.3.7 Multiple correlation coefficient: cdf, sf (Lee and Gurland)

    def fisher_r2_lee_cdf(self, IsGLM, X, f1, f2, L):
        return ctxm.fisher_r2_lee_cdf(self, IsGLM, X, f1, f2, L)


# 10.3.8 Multiple correlation coefficient: qtf, isf (Lee and Gurland)

    def fisher_r2_lee_qtf(self, IsGLM, LeftTail, RightTail, f1, f2, L):
        return ctxm.fisher_r2_lee_qtf(self, IsGLM, LeftTail, RightTail, f1, f2, L)


# 10.3.9 Fisher 𝑅2,: confidence limit for rho^2

    def fisher_r2_lee_cl(self):
        return ctxm.fisher_r2_lee_cl(self)


# 10.3.10 Central Wilks’ Lambda: cdf, sf (Rao)

    def wilks_lambda_rao_cdf(self, p, f1, f2, l, LeftTail, Righttail):
        return ctxm.wilks_lambda_rao_cdf(self, p, f1, f2, l, LeftTail, Righttail)


# 10.3.11 Central Wilks’ Lambda: qtf, isf (Rao)

    def wilks_lambda_rao_qtf(self, ctx, LeftTail, Righttail, p, f1, f2):
        return ctxm.wilks_lambda_rao_qtf(self, ctx, LeftTail, Righttail, p, f1, f2)


# 10.3.12 Central Hotelling’s 𝑇2: cdf, sf (Pillai and Young)

    def hotelling_t2_mu3_cdf(self, ctx, p, m, n, x):
        return ctxm.hotelling_t2_mu3_cdf(self, ctx, p, m, n, x)


# 10.3.13 Central Hotelling’s 𝑇2: qtf, isf (Pillai and Young)

    def hotelling_t2_mu3_qtf(self, ctx, p, m, n, x, LeftTail, Righttail):
        return ctxm.hotelling_t2_mu3_qtf(self, ctx, p, m, n, x, LeftTail, Righttail)


# 10.3.14 Central Pillai’s 𝑉 : cdf, sf (Ginzberg)

    def pillai_v_mu3_cdf(self, ctx, p, N1, n2, x):
        return ctxm.pillai_v_mu3_cdf(self, ctx, p, N1, n2, x)


# 10.3.15 Central Pillai’s 𝑉 : qtf, isf (Ginzberg)

    def pillai_v_mu3_qtf(self, ctx, p, n1, n2, LeftTail, Righttail):
        return ctxm.pillai_v_mu3_qtf(self, ctx, p, n1, n2, LeftTail, Righttail)


# 10.3.16 Product of independent beta variables: cdf, sf (Nagarsenker)

    def beta_product_mu3_cdf(self, ctx, p, b, c, x):
        return ctxm.beta_product_mu3_cdf(self, ctx, p, b, c, x)


# 10.3.17 Product of independent beta variables: qtf, isf (Nagarsenker)

    def beta_product_mu3_qtf(self, ctx, LeftTail, RightTail, p, b, c):
        return ctxm.beta_product_mu3_qtf(self, ctx, LeftTail, RightTail, p, b, c)


# %%%  10.4 Approximations based on the noncentral chi-squared distribution


# 10.4.1 Non-central Wilks’ Lambda (GLM): cdf and sf (Fujikoshi)

    def wilks_lambda_glm_chi2_cdf(self):
        return ctxm.wilks_lambda_glm_chi2_cdf(self)


# 10.4.2 Non-central Wilks’ Lambda (independence): cdf and sf (Lee)

    def wilks_lambda_ind_chi2_cdf(self):
        return ctxm.wilks_lambda_ind_chi2_cdf(self)


# 10.4.3 Non-central Pillai’s V (GLM): cdf and sf Fujikoshi

    def pillai_v_glm_chi2_cdf(self):
        return ctxm.pillai_v_glm_chi2_cdf(self)


# 10.4.4 Non-central Pillai’s V (independence): cdf and sf (Lee)

    def pillai_v_ind_chi2_cdf(self):
        return ctxm.hotelling_t2_glm_mu2_cdf(self)


# 10.4.5 Non-central Hotelling 𝑇2 (GLM): cdf and sf (Fujikoshi)

    def hotelling_t2_glm_chi2_cdf(self):
        return ctxm.hotelling_t2_glm_mu2_cdf(self)


# 10.4.6 Non-central Hotelling 𝑇2 (independence): cdf and sf (Lee)

    def hotelling_t2_ind_chi2_cdf(self):
        return ctxm.hotelling_t2_glm_mu2_cdf(self)


# %%%  10.5 Approximations based on the noncentral F or beta distribution


# 10.5.1 Multiple correlation coefficient (Lee and Gurland)

    def fisher_r2_lee_mu3_cdf(self, ctx, r2, f1, f2, Rho2):
        return ctxm.fisher_r2_lee_mu3_cdf(self, ctx, r2, f1, f2, Rho2)


# 10.5.2 Noncentral Wilks’ Lambda under the GLM or independence alternative

    def wilks_lambda_glm_mu2_cdf(self):
        return ctxm.wilks_lambda_glm_mu2_cdf(self)


# 10.5.3 Noncentral Hotelling’s T under the GLM or independence alternative

    def hotelling_t2_glm_mu2_cdf(self):
        return ctxm.hotelling_t2_glm_mu2_cdf(self)


# 10.5.4 Noncentral Pillai’s V under the GLM or independence alternative

    def pillai_v_glm_mu2_cdf(self):
        return ctxm.pillai_v_glm_mu2_cdf(self)


# 10.5.5 Noncentral Roy’s largest root under the GLM or independence alternative


    def roy_glm_mu2_cdf(self, ctx, IsRho, Model, p, m, n, x, omega):
        return ctxm.roy_glm_mu2_cdf(self, ctx, IsRho, Model, p, m, n, x, omega)


# %%% 10.6 Approximations based on hypergeometric functions of scalar argument


# 10.6.1 Hypergeometric function 1𝐹1 for matrix argument (Butler’s approximation)

    def hypergeom_matrix_1f1_butler(self, r2, f1, f2, Rho2):
        return ctxm.hypergeom_matrix_1f1_butler(self, r2, f1, f2, Rho2)


# 10.6.3 Hypergeometric function 2𝐹1 for matrix argument (Butler’s approximation)

    def hypergeom_matrix_2f1_butler(self, a, b, c, x):
        return ctxm.hypergeom_matrix_2f1_butler(self, a, b, c, x)






# %% 12 Numerical calculus (multiprecision floating point arithmetic)

# %%%  12.1 Polynomials

    def polyval(self, coeffs, x, derivative=False):
        res = dp.polyval(coeffs, x, derivative)
        return res

    def polyroots(self, coeffs, maxsteps=50, cleanup=True, extraprec=10, error=False, roots_init=None):
        res = dp.polyroots(coeffs, maxsteps, cleanup, extraprec, error, roots_init)
        return res


# %%%  12.2 Rootfinder

    def findroot(self, f, x0, solver='secant', tol=None, verbose=False, verify=True, **kwargs):
        #x0 = self.t(x0)
        # need to allow for tuples
        tol = self.t(tol)
        res = dp.findroot(f, x0, solver, tol, verbose, verify, **kwargs)
        return res


# %%%  12.3 Sums, products, limits and extrapolation


    def nsum(self, f, *intervals, **options):
        res = dp.nsum(f, *intervals, **options)
        return res

    def sumem(self, f, interval, tol=None, reject=10, integral=None, adiffs=None, bdiffs=None, verbose=False, error=False, _fast_abort=False):
        res = dp.sumem(f, interval, tol, reject, integral, adiffs, bdiffs, verbose, error, _fast_abort)
        return res

    def sumap(self, f, interval, integral=None, error=False):
        res = dp.sumap(f, interval, integral, error)
        return res

    def nprod(self, f, interval, nsum=False, **kwargs):
        res = dp.nprod(f, interval, nsum, **kwargs)
        return res

    def limit(self, f, x, direction=1, exp=False, **kwargs):
        res = dp.limit(f, x, direction, exp, **kwargs)
        return res

    def richardson(self, seq):
        res = dp.richardson(seq)
        return res

    def shanks(self, seq, table=None, randomized=False):
        res = dp.shanks(seq, table, randomized)
        return res

    def levin(self, method='levin', variant='u'):
        res = dp.levin( method, variant)
        return res

    def cohen_alt(self):
        res = dp.cohen_alt()
        return res




# %%%  12.4 Numerical differentiation and ordinary differential equations


    def diff(self, f, x, n=1, **options):
        try:
            x = list(x)
            x = [self.t(_) for _ in x]
        except TypeError:
            x = self.t(x)
        print("x:", x)
        res = dp.diff(f, x, n, **options)
        return res


    def diffs(self, f, x, n=None, **options):
        res = dp.diffs(f, x, n, **options)
        return res


    def diffs_prod(self, factors):
        res = dp.diffs_prod(factors)
        return res


    def diffs_exp(self, fdiffs):
        res = dp.diffs_exp(fdiffs)
        return res


    def differint(self, f, x, n=1, x0=0):
        res = dp.differint(f, x, n, x0)
        return res


    def odefun(self, F, x0, y0, tol=None, degree=None, method='taylor', verbose=False):
        res = dp.odefun(F, x0, y0, tol, degree, method, verbose)
        return res



# %%%  12.5 Numerical integration

    def quad(self, f, *points, **kwargs):
        res = dp.quad(f, *points, **kwargs)
        return res

    def quadsubdiv(self, f, interval, tol=None, maxintervals=None,  **kwargs):
        res = dp.quadsubdiv(f, interval, tol, maxintervals, **kwargs)
        return res


    def quadosc(self, f, interval, omega=None, period=None, zeros=None):
        res = dp.quadosc(f, interval, omega, period, zeros)
        return res




# %%%  12.6 Numerical inverse Laplace transform


    def invertlaplace(self, f, t, **kwargs):
        res = dp.invertlaplace(f, t, **kwargs)
        return res



# %%%  12.7 Function approximation



    def taylor(self, f, x, n, **options):
        res = dp.taylor(f, x, n, **options)
        return res


    def pade(self, a, L, M):
        res = dp.pade(a, L, M)
        return res


    def chebyfit(self, f, interval, N, error=False):
        res = dp.chebyfit(f, interval, N, error)
        return res


    def fourier(self, f, interval, N):
        res = dp.fourier(f, interval, N)
        return res


    def fourierval(self, series, interval, x):
        res = dp.fourierval(series, interval, x)
        return res




# %%%  12.8 Number identification


    def identify(self, x, constants=[], tol=None, maxcoeff=1000, full=False, verbose=False):
        res = dp.identify(x, constants, tol, maxcoeff, full, verbose)
        return res


    def findpoly(self, x, n=1, **kwargs):
        res = dp.findpoly(x, n, **kwargs)
        return res


    def pslq(self, x, tol=None, maxcoeff=1000, maxsteps=100, verbose=False):
        res = dp.pslq(x, tol, maxcoeff, maxsteps, verbose)
        return res






# %% 12 Algebra with random variables

# 12.1-12.2 is just text


# Helper functions

    def stirling1(self, r, j):
        r = int(r)
        j = int(j)
        return self.t(mpm.stirling1(r, j))

    def stirling2(self, r, j):
        r = int(r)
        j = int(j)
        return self.t(mpm.stirling2(r, j))


# %%% 12.3 Probability density function (pdf)

# 12.3.1 Calculating the pdf from the cdf

    def pdf_from_cdf(self):
        return ctxm.pdf_from_cdf(self)

# 12.3.2 Calculating the pdf from the characteristic function
    def pdf_from_cf(self):
        return ctxm.pdf_from_cf(self)


# %%% 12.4 Probability mass function (pmf)

# 12.4.1 Calculating the pmf from the cdf

    def pmf_from_cdf(self):
        return ctxm.pmf_from_cdf(self)

# 12.4.2 Calculating the pmf from the characteristic function
    def pmf_from_cf(self):
        return ctxm.pmf_from_cf(self)

# 12.4.3 Calculating the pmf from the factorial moments
    def pmf_from_factorialmoments(self):
        return ctxm.pmf_from_factorialmoments(self)


# 12.4.4 Approximating the pmf with asymptotic expansions
    # no general function


# %%% 12.5 Cumulative distribution function (cdf)

# 12.5.1 Calculating the cdf from the pdf

    def cdf_from_pdf(self):
        return ctxm.cdf_from_pdf(self)

# 12.5.2 Calculating the cdf from the pmf vector
    def cdf_from_pmf_vector(self):
        return ctxm.cdf_from_pmf_vector(self)


# 12.5.3 Calculating the cdf from the characteristic function, continuous cdf

    def cdf_from_cf_continuous(self):
        return ctxm.cdf_from_cf_continuous(self)


# 12.5.4 Calculating the cdf from the characteristic function (lattice distribution)

    def cdf_from_cf_lattice(self):
        return ctxm.cdf_from_cf_lattice(self)

# 12.5.5 Calculating the cdf from the factorial moments (lattice distributions)
    def cdf_from_factorial_moments_lattice(self):
        return ctxm.cdf_from_factorial_moments_lattice(self)


# %%% 12.6 Percentage point function

# 12.6.1 Calculating the percentage point function from the cdf

    def qtf_from_cdf(self):
        return ctxm.qtf_from_cdf(self)


# 12.6.2 Approximating the pmf with asymptotic expansions
    # no general function


# %%% 12.7 Characteristic function

# 12.7.1 Calculating the characteristic function from the pdf

    def cf_from_pdf(self, cf):
        return ctxm.cf_from_pdf(self, cf)

# 12.7.2 Calculating the characteristic function from the pmf (lattice distribution)
    def cf_from_pmf(self, cf):
        return ctxm.cf_from_pmf(self, cf)

# 12.7.3 Calculating the characteristic function from the percentage point function
    def cf_from_qtf(self):
        return ctxm.cf_from_qtf(self)

# 12.7.4 Calculating the characteristic function from the raw moments
    def cf_from_rawmoments(self):
        return ctxm.cf_from_rawmoments(self)


# %%% 12.8 Moment generating function

# 12.8.1 Calculating the moment-generating function from the pdf

    def mgf_from_pdf(self):
        return ctxm.mgf_from_pdf(self)

# 12.8.2 Calculating the moment-generating function from the characteristic function
    def mgf_from_cf(self):
        return ctxm.mgf_from_cf(self)

# 12.8.3 Calculating the moment-generating function from the cumulant-generating function
    def mgf_from_cgf(self):
        return ctxm.mgf_from_cgf(self)

# 12.8.4 Calculating the moment-generating function from the probability-generating function
    def mgf_from_pgf(self):
        return ctxm.mgf_from_pgf(self)

# 12.8.5 Calculating the moment-generating function from the raw moments
    def mgf_from_rawmoments(self):
        return ctxm.mgf_from_rawmoments(self)


# %%% 12.9 Cumulant generating function

# 12.9.1 Calculating the cumulant-generating function from the characteristic function

    def cgf_from_cf(self):
        return ctxm.cgf_from_cf(self)

# 12.9.2 Calculating the cumulant-generating function from the moment-generating function
    def cgf_from_mgf(self):
        return ctxm.cgf_from_mgf(self)

# 12.9.3 Calculating the cumulant-generating function from the probability-generating function
    def cgf_from_pgf(self):
        return ctxm.cgf_from_pgf(self)

# 12.9.4 Calculating the cumulant-generating function from the cumulants
    def cgf_from_cumulants(self):
        return ctxm.cgf_from_cumulants(self)


# %%% 12.10 Probability generating function

# 12.10.1 Calculating the probability-generating function from the pmf vector

    def pgf_from_pmf_vector(self):
        return ctxm.pgf_from_pmf_vector(self)

# 12.10.1 Calculating the probability-generating function from the pmf vector
    def pgf_from_mgf(self):
        return ctxm.pgf_from_mgf(self)


# %%% 12.11 Factorial Moments

# 12.11.1 Calculating the factorial moments from the raw moments

    def factorialmoments_from_rawmoments(self, mraw):
        return ctxm.factorialmoments_from_rawmoments(self, mraw)

# 12.11.2 Calculating the factorial moments from the cumulants
    def factorialmoments_from_cumulants(self, mraw):
        return ctxm.factorialmoments_from_cumulants(self, mraw)


# %%% 12.12 Raw Moments

# 12.12.1 Calculating the raw moments from the pdf

    def rawmoments_from_pdf(self, pdf):
        return ctxm.rawmoments_from_pdf(self, pdf)

# 12.12.2 Calculating the raw moments from the pmf vector
    def rawmoments_from_pmfvector(self, x, nl, order, show=False):
        return ctxm.rawmoments_from_pmfvector(self, x, nl, order, show)

# 12.12.3 Calculating the raw moments from the factorial moments
    def rawmoments_from_factorialmoments(self, mfac):
        return ctxm.rawmoments_from_factorialmoments(self, mfac)

# 12.12.4 Calculating the raw moments from the central moments
    def rawmoments_from_centralmoments(self, mu):
        return ctxm.rawmoments_from_centralmoments(self, mu)

# 12.12.4 Calculating the raw moments from the central moments
    def rawmoments_from_centralmoments_list(self, mu, mean):
        '''Calculates the raw moments from the central moments'''
        return ctxm.rawmoments_from_centralmoments_list(self, mu, mean)

# 12.12.5 Calculating the raw moments from the cumulants
    def rawmoments_from_cumulants(self, kappa):
        return ctxm.rawmoments_from_cumulants(self, kappa)

    def rawmoments_from_cumulants_list(self, kappa):
        '''Calculates the raw moments from the cumulants'''
        return ctxm.rawmoments_from_cumulants_list(self, kappa)

# 12.12.6 Calculating the raw moments from the moment-generating function
    def rawmoments_from_mgf(self):
        return ctxm.rawmoments_from_mgf(self)

# 12.12.7 Calculating the raw moments from the characteristic function
    def rawmoments_from_cf(self):
        return ctxm.rawmoments_from_cf(self)

# 12.12.8 Calculating the raw moments from the probability-generating function
    def rawmoments_from_pgf(self):
        return ctxm.rawmoments_from_pgf(self)


# %%% 12.13 Central Moments

# 12.13.1 Calculating the central moments from the factorial moments

    def centralmoments_from_factorialmoments(self, mfac):
        return ctxm.centralmoments_from_factorialmoments(self, mfac)

# 12.13.1 Calculating the central moments from the raw moments
    def centralmoments_from_rawmoments(self, mraw):
        return ctxm.centralmoments_from_rawmoments(self, mraw)

# 12.13.2 Calculating the central moments from the cumulants
    def centralmoments_from_cumulants(self):
        return ctxm.centralmoments_from_cumulants(self)


# %%% 12.14 Cumulants

# 12.14.1 Calculating the cumulants from the pmf vector

    def cumulants_from_pmfvector(self, x, nl, order, show=False):
        return ctxm.cumulants_from_pmfvector(self, x, nl, order, show)

# 12.14.2 Calculating the cumulants from the factorial moments
    def cumulants_from_factorialmoments(self, mfac):
        return ctxm.cumulants_from_factorialmoments(self, mfac)

# 12.14.3 Calculating the cumulants from the raw moments
    def cumulants_from_rawmoments(self, mu):
        return ctxm.cumulants_from_rawmoments(self, mu)

    def cumulants_from_rawmoments_list(self, mu):
        '''Calculates the cumulants from the raw moments'''
        return ctxm.cumulants_from_rawmoments_list(self, mu)

# 12.14.4 Calculating the cumulants from the central moments
    def cumulants_from_centralmoments(self, mu):
        return ctxm.cumulants_from_centralmoments(self, mu)

    def cumulants_from_centralmoments_list(self, mu, mean):
        '''Calculates the cumulants from the central moments'''
        return ctxm.cumulants_from_centralmoments_list(self, mu, mean)

# 12.14.5 Calculating the cumulants from the cumulant-generating function
    def cumulants_from_cgf(self, cgf):
        return ctxm.cumulants_from_cgf(self, cgf)


# 12.15-12.18 is just text





# %% 8 Elliptic functions and integrals



# %%%  8.1 Carlson symmetric elliptic integrals

# 8.1.1 Carlson symmetric elliptic integral of the first kind, 𝑅𝐹 (𝑥, 𝑦, 𝑧)

    def elliptic_rf(self, x, y, z):
        '''Carlson symmetric elliptic integral of the first kind,
        𝑅𝐹 (𝑥, 𝑦, 𝑧)'''
        x = self.t(x)
        y = self.t(y)
        z = self.t(z)
        return self._fm3(mpm.elliptic_rf, x, y, z)


# 8.1.2 Carlson completely symmetric elliptic integral of the second kind,
    # 𝑅𝐺(𝑥, 𝑦, 𝑧)

    def elliptic_rg(self, x, y, z):
        '''Carlson completely symmetric elliptic integral of the second kind,
        𝑅𝐺(𝑥, 𝑦, 𝑧)'''
        x = self.t(x)
        y = self.t(y)
        z = self.t(z)
        return self._fm3(mpm.elliptic_rg, x, y, z)


# 8.1.3 Carlson symmetric elliptic integral of the third kind, 𝑅𝐽 (𝑥, 𝑦, 𝑧, 𝑝)

    def elliptic_rj(self, x, y, z, p):
        '''Carlson symmetric elliptic integral of the third kind,
        𝑅𝐽 (𝑥, 𝑦, 𝑧, 𝑝)'''
        x = self.t(x)
        y = self.t(y)
        z = self.t(z)
        p = self.t(p)
        return self._fm4(mpm.elliptic_rj, x, y, z, p)


# 8.1.4 Carlson symmetric elliptic integral of the second kind, 𝑅𝐷(𝑥, 𝑦, 𝑧)

    def elliptic_rd(self, x, y, z):
        '''Carlson symmetric elliptic integral of the second kind,
        𝑅𝐷(𝑥, 𝑦, 𝑧)'''
        x = self.t(x)
        y = self.t(y)
        z = self.t(z)
        return self._fm3(mpm.elliptic_rd, x, y, z)


# 8.1.5 Carlson degenerate symmetric elliptic integral of the first kind,
    # 𝑅𝐶(𝑥, 𝑦)

    def elliptic_rc(self, x, y):
        '''Carlson degenerate symmetric elliptic integral of the first kind,
        𝑅𝐶(𝑥, 𝑦)'''
        x = self.t(x)
        y = self.t(y)
        return self._fm2(mpm.elliptic_rc, x, y)





# %%%  8.2 Legendre elliptic integrals (elliptic parameter 𝑚)


# 8.2.1 Legendre complete elliptic integral of the first kind, 𝐾(m)

    def m_elliptic_k(self, m):
        '''Legendre complete elliptic integral of the first kind, 𝐾(m)'''
        m = self.t(m)
        return self._fm1(mpm.m_elliptic_k, m)


# 8.2.2 Legendre complete elliptic integral of the second kind, 𝐸(m)

    def m_elliptic_e(self, m):
        '''Legendre complete elliptic integral of the second kind, 𝐸(m)'''
        m = self.t(m)
        return self._fm1(mpm.m_elliptic_e, m)


# 8.2.3 Legendre complete elliptic integral of the third kind, Π(𝑛, m)

    def m_elliptic_pi(self, n, m):
        '''Legendre complete elliptic integral of the third kind, Π(𝑛, m)'''
        n = self.t(n)
        m = self.t(m)
        return self._fm2(mpm.m_elliptic_pi, n, m)


# 8.2.4 Legendre incomplete elliptic integral of the first kind, 𝐹(𝜑, m)

    def m_elliptic_f(self, phi, m):
        '''Legendre incomplete elliptic integral of the first kind, 𝐹(𝜑, m)'''
        phi = self.t(phi)
        m = self.t(m)
        return self._fm2(mpm.m_elliptic_f, phi, m)


# 8.2.5 Legendre incomplete elliptic integral of the second kind, 𝐸(𝜑, m)

    def m_elliptic_e_inc(self, phi, m):
        '''Legendre incomplete elliptic integral of the second kind, 𝐸(𝜑, m)'''
        phi = self.t(phi)
        m = self.t(m)
        return self._fm2(mpm.m_elliptic_e_inc, phi, m)


# 8.2.6 Legendre incomplete elliptic integral of the third kind, Π(𝑛, 𝜑, m)

    def m_elliptic_pi_inc(self, n, phi, m):
        '''Legendre incomplete elliptic integral of the third kind,
         Π(𝑛, 𝜑, m)'''
        n = self.t(n)
        phi = self.t(phi)
        m = self.t(m)
        return self._fm3(mpm.m_elliptic_pi_inc, n, phi, m)





# %%%  8.3 Legendre elliptic integrals (elliptic parameter 𝑘)


# 8.3.1 Legendre complete elliptic integral of the first kind, 𝐾(𝑘)

    def elliptic_k(self, k):
        '''Legendre complete elliptic integral of the first kind, 𝐾(𝑘)'''
        k = self.t(k)
        return self._fm1(mpm.elliptic_k, k)


# 8.3.2 Legendre complete elliptic integral of the second kind, 𝐸(𝑘)

    def elliptic_e(self, k):
        '''Legendre complete elliptic integral of the second kind, 𝐸(𝑘)'''
        k = self.t(k)
        return self._fm1(mpm.elliptic_e, k)


# 8.3.3 Legendre complete elliptic integral of the third kind, Π(𝑛, 𝑘)

    def elliptic_pi(self, n, k):
        '''Legendre complete elliptic integral of the third kind, Π(𝑛, 𝑘)'''
        n = self.t(n)
        k = self.t(k)
        return self._fm2(mpm.elliptic_pi, n, k)


# 8.3.4 Legendre incomplete elliptic integral of the first kind, 𝐹(𝜑, 𝑘)

    def elliptic_f(self, phi, k):
        '''Legendre incomplete elliptic integral of the first kind, 𝐹(𝜑, 𝑘)'''
        phi = self.t(phi)
        k = self.t(k)
        return self._fm2(mpm.elliptic_f, phi, k)


# 8.3.5 Legendre incomplete elliptic integral of the second kind, 𝐸(𝜑, 𝑘)

    def elliptic_e_inc(self, phi, k):
        '''Legendre incomplete elliptic integral of the second kind, 𝐸(𝜑, 𝑘)'''
        phi = self.t(phi)
        k = self.t(k)
        return self._fm2(mpm.elliptic_e_inc, phi, k)


# 8.3.6 Legendre incomplete elliptic integral of the third kind, Π(𝑛, 𝜑, 𝑘)

    def elliptic_pi_inc(self, n, phi, k):
        '''Legendre incomplete elliptic integral of the third kind,
         Π(𝑛, 𝜑, 𝑘)'''
        n = self.t(k)
        phi = self.t(phi)
        k = self.t(k)
        return self._fm3(mpm.elliptic_pi_inc, n, phi, k)



# 8.3.7 Jacobi Zeta function, 𝑍(𝜑, 𝑘)

    def jacobi_zeta(self, phi, k):
        '''Jacobi Zeta function, 𝑍(𝜑, 𝑘)'''
        phi = self.t(phi)
        k = self.t(k)
        return self._fm2(mpm.jacobi_zeta, phi, k)


# 8.3.8 Heuman’s Lambda function, Λ(𝜑, 𝑘)

    def heuman_lambda(self, phi, k):
        '''Heuman’s Lambda function, Λ(𝜑, 𝑘)'''
        phi = self.t(phi)
        k = self.t(k)
        return self._fm2(mpm.heuman_lambda, phi, k)





# %%%  8.4 Jacobi elliptic functions

##    def ellipfun(self, kind, u=None, m=None, q=None, k=None, tau=None):
##        u = self.t(u)
##        m = self.t(m)
##        return mpm.ellipfun('sn', u, m)


# 8.4.1 Jacobi elliptic function sn

    def jacobi_sn(self, u, k):
        '''Jacobi elliptic function sn'''
        u = self.t(u)
        k = self.t(k)
        return self._fm2(mpm.jacobi_sn, u, k)


# 8.4.2 Jacobi elliptic function cn

    def jacobi_cn(self, u, k):
        '''Jacobi elliptic function cn'''
        u = self.t(u)
        k = self.t(k)
        return self._fm2(mpm.jacobi_cn, u, k)

# 8.4.3 Jacobi elliptic function dn

    def jacobi_dn(self, u, k):
        '''Jacobi elliptic function dn'''
        u = self.t(u)
        k = self.t(k)
        return self._fm2(mpm.jacobi_dn, u, k)

# 8.4.4 Jacobi elliptic function ns

    def jacobi_ns(self, u, k):
        '''Jacobi elliptic function ns'''
        u = self.t(u)
        k = self.t(k)
        return self._fm2(mpm.jacobi_ns, u, k)

# 8.4.5 Jacobi elliptic function nc

    def jacobi_nc(self, u, k):
        '''Jacobi elliptic function nc'''
        u = self.t(u)
        k = self.t(k)
        return self._fm2(mpm.jacobi_nc, u, k)

# 8.4.6 Jacobi elliptic function nd

    def jacobi_nd(self, u, k):
        '''Jacobi elliptic function nd'''
        u = self.t(u)
        k = self.t(k)
        return self._fm2(mpm.jacobi_nd, u, k)

# 8.4.7 Jacobi elliptic function sc

    def jacobi_sc(self, u, k):
        '''Jacobi elliptic function sc'''
        u = self.t(u)
        k = self.t(k)
        return self._fm2(mpm.jacobi_sc, u, k)

# 8.4.8 Jacobi elliptic function sd

    def jacobi_sd(self, u, k):
        '''Jacobi elliptic function sd'''
        u = self.t(u)
        k = self.t(k)
        return self._fm2(mpm.jacobi_sd, u, k)

    def jacobi_dc(self, u, k):
        '''Jacobi elliptic function dc'''
        u = self.t(u)
        k = self.t(k)
        return self._fm2(mpm.jacobi_dc, u, k)

    def jacobi_ds(self, u, k):
        '''Jacobi elliptic function ds'''
        u = self.t(u)
        k = self.t(k)
        return self._fm2(mpm.jacobi_ds, u, k)

# 8.4.11 Jacobi elliptic function cs

    def jacobi_cs(self, u, k):
        '''Jacobi elliptic function cs'''
        u = self.t(u)
        k = self.t(k)
        return self._fm2(mpm.jacobi_cs, u, k)

# 8.4.12 Jacobi elliptic function cd

    def jacobi_cd(self, u, k):
        '''Jacobi elliptic function cd'''
        u = self.t(u)
        k = self.t(k)
        return self._fm2(mpm.jacobi_cd, u, k)




# %%%  8.5 Jacobi theta functions and related functions

# 8.5.1 Jacobi theta functions, general form

##
##    def jtheta(self, n, z, q, derivative=0):
##        n = int(n)
##        z = self.t(z)
##        q = self.t(q)
##        derivative = int(derivative)
##        return self._fm4(mpm.jtheta, n, z, q, derivative)




# %%%  8.5 Jacobi theta functions

##
##    def jtheta(self, n, z, q, derivative=0):
##        n = int(n)
##        z = self.t(z)
##        q = self.t(q)
##        derivative = int(derivative)
##        return self._fm4(mpm.jtheta, n, z, q, derivative)


# 8.5.1 Jacobi theta1 function

    def jacobi_theta1(self, z, q):
        '''Jacobi theta1 function'''
        z = self.t(z)
        q = self.t(q)
        return self._fm2(mpm.jacobi_theta1, z, q)



# 8.5.2 Jacobi theta2 function

    def jacobi_theta2(self, z, q):
        '''Jacobi theta2 function'''
        z = self.t(z)
        q = self.t(q)
        return self._fm2(mpm.jacobi_theta2, z, q)


# 8.5.3 Jacobi theta3 function

    def jacobi_theta3(self, z, q):
        '''Jacobi theta3 function'''
        z = self.t(z)
        q = self.t(q)
        return self._fm2(mpm.jacobi_theta3, z, q)


# 8.5.4 Jacobi theta4 function

    def jacobi_theta4(self, z, q):
        '''Jacobi theta4 function'''
        z = self.t(z)
        q = self.t(q)
        return self._fm2(mpm.jacobi_theta4, z, q)



# %%%  8.6 Conversions of parameters of elliptic functions


# 8.6.1 Elliptic nome q

    def qfrom(self, q=None, m=None, k=None, tau=None, qbar=None):
        '''Elliptic nome q'''
        return mpm.qfrom(kwargs)


# 8.6.2 Number-theoretic nome qbar

    def qbarfrom(self, q=None, m=None, k=None, tau=None, qbar=None):
        '''Number-theoretic nome qbar'''
        return mpm.qbarfrom(kwargs)


# 8.6.3 Elliptic parameter m

    def mfrom(self, q=None, m=None, k=None, tau=None, qbar=None):
        '''Elliptic parameter m'''
        return mpm.mfrom(kwargs)


# 8.6.4 Elliptic modulus k

    def kfrom(self, q=None, m=None, k=None, tau=None, qbar=None):
        '''Elliptic modulus k'''
        return mpm.kfrom(kwargs)

# 8.6.5 Elliptic half-period ratio tau

    def taufrom(self, q=None, m=None, k=None, tau=None, qbar=None):
        '''Elliptic modulus k'''

    def taufrom(self, **kwargs):
        return mpm.taufrom(kwargs)


# 8.6.6 Elliptic lattice roots in terms of Elliptic period ratio 𝜏

    def elliptic_roots(self, tau):
        '''Elliptic lattice roots in terms of Elliptic period ratio 𝜏'''
        tau = self.t(tau)
        return self._fm1(mpm.elliptic_roots, tau)

# 8.6.7 Elliptic lattice invariants

    def elliptic_invariants(self, tau):
        '''Elliptic lattice invariants'''
        tau = self.t(tau)
        return self._fm1(mpm.elliptic_roots, tau)



# %%%  8.7 Weierstrass elliptic functions

# 8.7.1 Weierstrass function ℘(𝑧, 𝜏 )

    def weierstrass_p_t(self, z, tau):
        '''Weierstrass function ℘(𝑧, 𝜏 )'''
        z = self.t(z)
        tau = self.t(tau)
        return self._fm2(mpm.weierstrass_p_t, z, tau)


# 8.7.2 Weierstrass function, first derivative: ℘′(𝑧, 𝜏 )

    def weierstrass_pprime_t(self, z, tau):
        '''Weierstrass function, first derivative: ℘′(𝑧, 𝜏 )'''
        z = self.t(z)
        tau = self.t(tau)
        return self._fm2(mpm.weierstrass_pprime_t, z, tau)


# 8.7.3 Inverse Weierstrass function ℘−1 (𝑧, 𝜏 )

    def weierstrass_pinv_t(self, z, tau):
        '''Inverse Weierstrass function ℘−1 (𝑧, 𝜏 )'''
        z = self.t(z)
        tau = self.t(tau)
        return self._fm2(mpm.weierstrass_pinv_t, z, tau)


# 8.7.4 Weierstrass Zeta

    def weierstrass_zeta_t(self, z, tau):
        '''Weierstrass Zeta'''
        z = self.t(z)
        tau = self.t(tau)
        return self._fm2(mpm.weierstrass_zeta_t, z, tau)


# 8.7.5 Weierstrass Sigma

    def weierstrass_sigma_t(self, z, tau):
        '''Weierstrass Sigma'''
        z = self.t(z)
        tau = self.t(tau)
        return self._fm2(mpm.weierstrass_sigma_t, z, tau)




# %%%  8.8 Modular forms


# 8.8.1 Dedekind eta function

    def dedekind_eta(self, tau):
        '''Dedekind eta function'''
        tau = self.t(tau)
        return self._fm1(mpm.dedekind_eta, tau)


# 8.8.2 Elliptic modular Lambda

    def modular_lambda(self, tau):
        '''Elliptic modular Lambda'''
        tau = self.t(tau)
        return self._fm1(mpm.modular_lambda, tau)



# 8.8.3 Elliptic modular Delta

    def modular_delta(self, tau):
        '''Elliptic modular Delta'''
        tau = self.t(tau)
        return self._fm1(mpm.modular_delta, tau)


# 8.8.4 Klein j-invariant

    def klein_j(self, tau):
        '''Klein j-invariant'''
        tau = self.t(tau)
        return self._fm1(mpm.klein_j, tau)












# %% 09 Lerch’s transcendent and related functions

# %%%  9.1 Overview LERCH’S TRANSCENDENT, POLYGAMMA


# 9.1.1 Lerch’s transcendent

    def lerch_phi(self, z, s, a):
        '''Lerch’s transcendent'''
        z = self.t(z)
        s = self.t(s)
        a = self.t(a)
        return self._fm3(mpm.lerch_phi, z, s, a)


# 9.1.2 Lerch’s zeta

    def lerch_zeta(self, lambda1, alpha, s):
        '''Lerch’s zeta'''
        lambda1 = self.t(lambda1)
        alpha = self.t(alpha)
        s = self.t(s)
        return self._fm3(mpm.lerch_zeta, lambda1, alpha, s)


# %%%  9.2 Polygamma functions



# 9.2.1 Polygamma function 𝜓𝑚(𝑥)

    def polygamma(self, m, z):
        '''Polygamma function 𝜓𝑚(𝑥)'''
        m = self.t(m)
        z = self.t(z)
        return self._fm2(mpm.polygamma, m, z)


# 9.2.2 TriGamma function 𝜓′(𝑥)

    def trigamma(self, z):
        '''TriGamma function 𝜓′(𝑥)'''
        z = self.t(z)
        return self._fm1(mpm.trigamma, z)


# 9.2.3 DiGamma function 𝜓(𝑥)

    def digamma(self, z):
        '''DiGamma function 𝜓(𝑥)'''
        z = self.t(z)
        return self._fm1(mpm.digamma, z)


# 9.2.4 Harmonic numbers

    def harmonic(self, z):
        '''Harmonic numbers'''
        z = self.t(z)
        return self._fm1(mpm.harmonic, z)


# %%%  9.3 Polylogarithms and related functions

# 9.3.1 Polylogarithm, Li𝑠(𝑧)

    def polylog(self, s, z):
        '''Polylogarithm, Li𝑠(𝑧)'''
        s = self.t(s)
        z = self.t(z)
        return self._fm2(mpm.polylog, s, z)


# 9.3.2 Trilogarithm Function, Li3(𝑧)

    def trilog(self, z):
        '''Trilogarithm Function, Li3(𝑧)'''
        z = self.t(z)
        return self._fm1(mpm.trilog, z)


# 9.3.3 Dilogarithm Function, Li2(𝑧)

    def dilog(self, z):
        '''Dilogarithm Function, Li2(𝑧)'''
        z = self.t(z)
        return self._fm1(mpm.dilog, z)


# 9.3.4 Generalized Clausen sine function
    def clausen_sin(self, s, z):
        '''Generalized Clausen sine function'''
        s = self.t(s)
        z = self.t(z)
        return self._fm2(mpm.clausen_sin, s, z)


# 9.3.5 Generalized Clausen cosine function

    def clausen_cos(self, s, z):
        '''Generalized Clausen cosine function'''
        s = self.t(s)
        z = self.t(z)
        return self._fm2(mpm.clausen_cos, s, z)


# 9.3.6 Classical Clausen function

    def clausen2(self, z):
        '''Classical Clausen function'''
        z = self.t(z)
        return self._fm1(mpm.clausen2, z)


# 9.3.7 Bose-Einstein integrals of real order

    def bose_einstein(self, s, z, real4real=True):
        '''Bose-Einstein integrals of real order'''
        s = self.t(s)
        z = self.t(z)
        return self._fm2(mpm.bose_einstein, s, z)


# 9.3.8 Fermi-Dirac integrals

    def fermi_dirac(self, s, z, real4real=True):
        '''Fermi-Dirac integrals'''
        s = self.t(s)
        z = self.t(z)
        return self._fm2(mpm.fermi_dirac, s, z)


# 9.3.9 Legendre’s chi function

    def legendre_chi(self, s, z, real4real=True):
        '''Legendre’s chi function'''
        s = self.t(s)
        z = self.t(z)
        return self._fm2(mpm.legendre_chi, s, z)


# 9.3.10 Inverse tangent integral

    def inverse_tan_integral(self, s, z):
        '''Inverse tangent integral'''
        s = self.t(s)
        z = self.t(z)
        return self._fm2(mpm.inverse_tan_integral, s, z)


# %%%  9.4 Hurwitz zeta function and related functions


# 9.4.1 Hurwitz zeta function

    def hurwitz_zeta(self, s, a, derivative=0):
        '''Hurwitz zeta function'''
        s = self.t(s)
        a = self.t(a)
        return self._fm2(mpm.hurwitz_zeta, s, a)

# 9.4.2 Generalized harmonic number function

    def harmonic2(self, z, r):
        '''Generalized harmonic number function'''
        z = self.t(z)
        r = self.t(r)
        return self._fm2(mpm.harmonic2, z, r)


# 9.4.3 Bernoulli numbers

    def bernoulli(self, n):
        '''Bernoulli numbers'''
        n = int(n)
        return self._fm1(mpm.bernoulli, n)


# 9.4.4 Bernoulli polynomials

    def bernpoly(self, n, z):
        '''Bernoulli polynomials'''
        n = int(n)
        z = self.t(z)
        return self._fm2(mpm.bernpoly, n, z)


# 9.4.5 Euler numbers

    def eulernum(self, n):
        '''Euler numbers'''
        n = int(n)
        return self._fm1(mpm.eulernum, n)


# 9.4.6 Euler polynomials

    def eulerpoly(self, n, z):
        '''Euler polynomials'''
        n = int(n)
        z = self.t(z)
        return self._fm2(mpm.eulerpoly, n, z)


# 9.4.7 Barnes G-function

    def barnes_g(self, z):
        '''Barnes G-function'''
        z = self.t(z)
        return self._fm1(mpm.barnes_g, z)


# 9.4.8 Logarithm of Barnes G function

    def logbarnes_g(self, z):
        '''Logarithm of Barnes G function'''
        z = self.t(z)
        return self._fm1(mpm.logbarnes_g, z)

# 9.4.9 Hyperfactorial

    def hyperfactorial(self, z):
        '''Hyperfactorial'''
        z = self.t(z)
        return self._fm1(mpm.hyperfactorial, z)


# 9.4.10 Superfactorial

    def superfactorial(self, z):
        '''Superfactorial'''
        z = self.t(z)
        return self._fm1(mpm.superfactorial, z)


# %%%  9.5 Dirichlet L series, Riemann zeta function and related functions


# 9.5.1 Riemann zeta function

    def zeta(self, s):
        '''Riemann zeta function'''
        s = self.t(s)
        return self._fm1(mpm.zeta, s)


# 9.5.2 Riemann 𝜁(𝑠) − 1

    def zetam1(self, s):
        '''Riemann 𝜁(𝑠) − 1'''
        s = self.t(s)
        return self._fm1(mpm.zetam1, s)


# 9.5.3 Riemann-Siegel theta function

    def hardy_theta(self, t):
        '''Riemann-Siegel theta function'''
        t = self.t(t)
        return self._fm1(mpm.hardy_theta, t)


# 9.5.4 Riemann-Siegel Z function

    def hardy_z(self, t):
        '''Riemann-Siegel Z function'''
        t = self.t(t)
        return self._fm1(mpm.hardy_z, t)


# 9.5.5 Riemann (Landau) function 𝜉(𝑠)

    def riemann_xi(self, s):
        '''Riemann (Landau) function 𝜉(𝑠)'''
        s = self.t(s)
        return self._fm1(mpm.riemann_xi, s)


# 9.5.6 Dirichlet eta function

    def dirichlet_eta(self, s):
        '''Dirichlet eta function'''
        s = self.t(s)
        return self._fm1(mpm.dirichlet_eta, s)


# 9.5.7 Dirichlet 𝜂(𝑠) − 1: etam1(s)

    def dirichlet_etam1(self, s):
        '''Dirichlet 𝜂(𝑠) − 1: etam1(s)'''
        s = self.t(s)
        return self._fm1(mpm.dirichlet_etam1, s)


# 9.5.8 Dirichlet Beta function

    def dirichlet_beta(self, s):
        '''Dirichlet Beta function'''
        s = self.t(s)
        return self._fm1(mpm.dirichlet_beta, s)


# 9.5.9 Dirichlet Lambda function

    def dirichlet_lambda(self, s):
        '''Dirichlet Lambda function'''
        s = self.t(s)
        return self._fm1(mpm.dirichlet_lambda, s)


# 9.5.10 The nth nontrivial zero of Riemann's zeta on the critical line

    def zeta_zero(self, n):
        '''The nth nontrivial zero of Riemann's zeta on the critical line'''
        n = int(n)
        return self._fm1(mpm.zeta_zero, n)













# %% 10 Hypergeometric Function 0_F_1 and related functions

# %%%  10.1 Overview

# 10.1.1 Confluent Hypergeometric Limit Function 0𝐹1

    def hyperg_0f1(self, b, x):
        '''Confluent Hypergeometric Limit Function 0𝐹1'''
        b = self.t(b)
        x = self.t(x)
        return self._fm2(mpm.hyperg_0f1, b, x)


# 10.1.2 Regularized Confluent Hypergeometric Limit Function 0𝐹1r

    def hyperg_0f1r(self, b, x):
        '''Regularized Confluent Hypergeometric Limit Function 0𝐹1'''
        b = self.t(b)
        x = self.t(x)
        return self._fm2(mpm.hyperg_0f1r, b, x)


##    def chi_squared_nc_0f1_nc_pdf(self, x, nu, lambda1):
##        x = self.t(x)
##        nu = self.t(nu)
##        return self._fm3(mpm.chi_squared_nc_0f1_nc_pdf, x, nu, lambda1)


# %%%  10.2 Bessel functions and modified Bessel functions of real or complex order

# 10.2.1 Bessel function of the 1st kind 𝐽𝜈(𝑥)

    def bessel_jv(self, nu, x, scaled = False):
        '''Bessel function of the 1st kind 𝐽𝜈(𝑥)'''
        nu = self.t(nu)
        x = self.t(x)
        return self._fm2b(mpm.bessel_jv, nu, x, scaled)

# 10.2.2 Bessel function of the 2nd kind 𝑌𝜈(𝑥)

    def bessel_yv(self, nu, x, scaled = False):
        '''Bessel function of the 2nd kind 𝑌𝜈(𝑥)'''
        nu = self.t(nu)
        x = self.t(x)
        return self._fm2b(mpm.bessel_yv, nu, x, scaled)


# 10.2.3 First derivative of the Bessel function of the first kind: 𝐽′𝜈(𝑥)

    def bessel_jv_prime(self, nu, x, scaled = False):
        '''First derivative of the Bessel function of the 1st kind 𝐽𝜈(𝑥)'''
        nu = self.t(nu)
        x = self.t(x)
        return self._fm2b(mpm.bessel_jv_prime, nu, x, scaled)


# 10.2.4 First derivative of the Bessel function of the 2nd kind: 𝑌′𝜈(𝑥)

    def bessel_yv_prime(self, nu, x, scaled = False):
        '''First derivative of the Bessel function of the 2nd kind 𝐽𝜈(𝑥)'''
        nu = self.t(nu)
        x = self.t(x)
        return self._fm2b(mpm.bessel_yv_prime, nu, x, scaled)


# 10.2.5 Zeros 𝑥𝑖 of the Bessel function of the first kind, 𝐽𝜈(𝑥𝑖) = 0

    def bessel_jv_zero(self, nu, m):
        '''Zeros 𝑥𝑖 of the Bessel function of the first kind, 𝐽𝜈(𝑥𝑖) = 0'''
        nu = self.t(nu)
        m = int(m)
        return self._fm2(mpm.bessel_jv_zero, nu, m)


# 10.2.6 Zeros 𝑥𝑖 of the Bessel function of the second kind, 𝑌𝜈(𝑥𝑖) = 0

    def bessel_yv_zero(self, nu, m):
        '''Zeros 𝑥𝑖 of the Bessel function of the second kind, 𝑌𝜈(𝑥𝑖) = 0'''
        nu = self.t(nu)
        m = int(m)
        return self._fm2(mpm.bessel_yv_zero, nu, m)




# %%%  10.3 Modified Bessel functions


# 10.3.1 Modified Bessel function of the 1st kind 𝐼𝜈(𝑥)

    def bessel_iv(self, nu, x, scaled = False):
        '''Bessel function of the 1st kind 𝐽𝜈(𝑥)'''
        nu = self.t(nu)
        x = self.t(x)
        return self._fm2b(mpm.bessel_iv, nu, x, scaled)


# 10.3.2 Modified Bessel function of the 2nd kind 𝐾𝜈(𝑥)

    def bessel_kv(self, nu, x, scaled = False):
        '''Bessel function of the 2nd kind 𝑌𝜈(𝑥)'''
        nu = self.t(nu)
        x = self.t(x)
        return self._fm2b(mpm.bessel_kv, nu, x, scaled)


# 10.3.3 First derivative of the Modified Bessel function of the 1st kind 𝐼'𝜈(𝑥)

    def bessel_iv_prime(self, nu, x, scaled = False):
        '''First derivative of the Modified Bessel function of the 1st kind 𝐼'𝜈(𝑥'''
        nu = self.t(nu)
        x = self.t(x)
        return self._fm2b(mpm.bessel_iv_prime, nu, x, scaled)


# 10.3.4 First derivative of the Modified Bessel function of the 2nd kind 𝐾'𝜈(𝑥)

    def bessel_kv_prime(self, nu, x, scaled = False):
        '''First derivative of the Modified Bessel function of the 2nd kind 𝐾'𝜈(𝑥)'''
        nu = self.t(nu)
        x = self.t(x)
        return self._fm2b(mpm.bessel_kv_prime, nu, x, scaled)


# 10.3.5 Marcum Q function

    def marcum_q(self, m, a, b):
        '''Marcum Q function'''
        m = self.t(m)
        a = self.t(a)
        b = self.t(b)
        return self._fm3(mpm.marcum_q, m, a, b)






# %%%  10.4 Spherical Bessel functions

    # See also: https://github.com/fredrik-johansson/mpmath/issues/319

# 10.4.1 Spherical Bessel function of the first kind, 𝑗𝑛(𝑥)

    def sph_bessel_jn(self, n, x, scaled = False):
        '''Spherical Bessel function of the first kind, 𝑗𝑛(𝑥)'''
        n = self.t(n)
        x = self.t(x)
        return self._fm2b(mpm.sph_bessel_jn, n, x, scaled)

# 10.4.2 Spherical Bessel function of the second kind, 𝑦𝑛(𝑥)

    def sph_bessel_yn(self, n, x, scaled = False):
        '''Spherical Bessel function of the second kind, 𝑦𝑛(𝑥)'''
        n = self.t(n)
        x = self.t(x)
        return self._fm2b(mpm.sph_bessel_yn, n, x, scaled)


# 10.4.3 First derivative of the spherical Bessel function of the first
    # kind, 𝑗′𝑛(𝑥)

    def sph_bessel_jn_prime(self, n, x, scaled = False):
        '''Spherical Bessel function of the first kind, 𝑗𝑛(𝑥)'''
        n = self.t(n)
        x = self.t(x)
        return self._fm2b(mpm.sph_bessel_jn_prime, n, x, scaled)


# 10.4.4 First derivative of the spherical Bessel function of the second
    # kind, 𝑦′𝑛(𝑥)

    def sph_bessel_yn_prime(self, n, x, scaled = False):
        '''Spherical Bessel function of the first kind, 𝑗𝑛(𝑥)'''
        n = self.t(n)
        x = self.t(x)
        return self._fm2b(mpm.sph_bessel_yn_prime, n, x, scaled)


# 10.4.5 Zeros 𝑥𝑖 of the spherical Bessel function of the first kind, 𝑗𝑛(𝑥𝑖) = 0

    def sph_bessel_jn_zero(self, n, m):
        '''Zeros 𝑥𝑖 of the spherical Bessel function of the first kind, 𝐽𝜈(𝑥𝑖) = 0'''
        n = int(n)
        m = int(m)
        return self._fm2(mpm.sph_bessel_jn_zero, n, m)


# 10.4.6 Zeros 𝑥𝑖 of the spherical Bessel function of the second kind, 𝑦𝑛(𝑥𝑖) = 0

    def sph_bessel_yn_zero(self, n, m):
        '''Zeros 𝑥𝑖 of the spherical Bessel function of the second kind, 𝑌𝜈(𝑥𝑖) = 0'''
        n = int(n)
        m = int(m)
        return self._fm2(mpm.sph_bessel_yn_zero, n, m)





# %%%  10.5 Modified Spherical Bessel functions


# 10.5.1 Modified Spherical Bessel function of the first kind, 𝑖𝑛(𝑥)

    def sph_bessel_in(self, n, x, scaled = False):
        '''Modified Spherical Bessel function of the first kind, 𝑖𝑛(𝑥)'''
        n = self.t(n)
        x = self.t(x)
        return self._fm2b(mpm.sph_bessel_in, n, x, scaled)

# 10.5.2 Modified Spherical Bessel function of the second kind, 𝑘𝑛(𝑥)

    def sph_bessel_kn(self, n, x, scaled = False):
        '''Modified Spherical Bessel function of the second kind, 𝑘𝑛(𝑥)'''
        n = self.t(n)
        x = self.t(x)
        return self._fm2b(mpm.sph_bessel_kn, n, x, scaled)


# 10.5.3 Modified Spherical Bessel function of the first kind, 𝑖𝑛(𝑥)

    def sph_bessel_in_prime(self, n, x, scaled = False):
        '''Modified Spherical Bessel function of the first kind, 𝑖𝑛(𝑥)'''
        n = self.t(n)
        x = self.t(x)
        return self._fm2b(mpm.sph_bessel_in_prime, n, x, scaled)


# 10.5.4 Modified Spherical Bessel function of the second kind, 𝑘𝑛(𝑥)

    def sph_bessel_kn_prime(self, n, x, scaled = False):
        '''Modified Spherical Bessel function of the second kind, 𝑘𝑛(𝑥)'''
        n = self.t(n)
        x = self.t(x)
        return self._fm2b(mpm.sph_bessel_kn_prime, n, x, scaled)


# 10.5.5  Bessel bessel polynomial besselpoly(n, x)

    def besselpoly(self, n, x):
        '''Bessel bessel polynomial besselpoly(n, x)'''
        n = self.t(n)
        x = self.t(x)
        return self._fm2(mpm.besselpoly, n, x)


# 10.5.6  Reverse Bessel bessel polynomial besseltheta(n, x)

    def besseltheta(self, n, x):
        '''Reverse Bessel bessel polynomial besseltheta(n, x)'''
        n = self.t(n)
        x = self.t(x)
        return self._fm2(mpm.besseltheta, n, x)






# %%%  10.6 Hankel functions


# 10.6.1 Hankel function of the first kind 𝐻1,𝜈(𝑥)

    def hankel_h1(self, n, z, scaled = False):
        '''Hankel function of the first kind 𝐻1,𝜈(𝑥)'''
        n = self.t(n)
        z = self.t(z)
        return self._fm2b(mpm.hankel_h1, n, z, scaled)


# 10.6.2 Hankel function of the second kind 𝐻2,𝜈(𝑥)

    def hankel_h2(self, n, z, scaled = False):
        '''Hankel function of the second kind 𝐻2,𝜈(𝑥)'''
        n = self.t(n)
        z = self.t(z)
        return self._fm2b(mpm.hankel_h2, n, z, scaled)


# 10.6.3 Spherical Hankel function of the first kind, ℎ1,𝑛(𝑥)

    def sph_hankel_h1(self, n, z, scaled = False):
        '''Spherical Hankel function of the first kind, ℎ1,𝑛(𝑥)'''
        n = self.t(n)
        z = self.t(z)
        return self._fm2b(mpm.sph_hankel_h1, n, z, scaled)

# 10.6.4 Spherical Hankel function of the second kind, ℎ2,𝑛(𝑥)

    def sph_hankel_h2(self, n, z, scaled = False):
        '''Spherical Hankel function of the second kind, ℎ2,𝑛(𝑥)'''
        n = self.t(n)
        z = self.t(z)
        return self._fm2b(mpm.sph_hankel_h2, n, z, scaled)





# %%%  10.7 Airy functions

# 10.7.1 Airy function Ai

    def airy_ai(self, z, scaled = False):
        '''Airy function Ai'''
        z = self.t(z)
        return self._fm1(mpm.airy_ai, z)


# 10.7.2 Airy function Bi

    def airy_bi(self, z, scaled = False):
        '''Airy function Bi'''
        z = self.t(z)
        return self._fm1(mpm.airy_bi, z)


# 10.7.5 Airy Ai'(x)

    def airy_ai_prime(self, z, scaled = False):
        '''Airy Ai'(x)'''
        z = self.t(z)
        return self._fm1(mpm.airy_ai_prime, z)


# 10.7.6 Airy Bi'(x)

    def airy_bi_prime(self, z, scaled = False):
        '''Airy Bi'(x)'''
        z = self.t(z)
        return self._fm1(mpm.airy_bi_prime, z)


# 10.7.3 Zeros 𝑥𝑖 of the Airy function Ai, Ai(𝑥𝑖) = 0

    def airy_ai_zero(self, k):
        '''Zeros 𝑥𝑖 of the Airy function Ai, Ai(𝑥𝑖) = 0'''
        k = int(k)
        return self._fm1(mpm.airy_ai_zero, k)


# 10.7.4 Zeros 𝑥𝑖 of the Airy function Bi, Bi(𝑥𝑖) = 0

    def airy_bi_zero(self, k):
        '''Zeros 𝑥𝑖 of the Airy function Bi, Bi(𝑥𝑖) = 0'''
        k = int(k)
        return self._fm1(mpm.airy_bi_zero, k)





# %%%  10.8 Kelvin functions


# 10.8.1 Kelvin function ber

    def kelvin_ber(self, nu, x, scaled):
        '''Kelvin function ber'''
        nu = self.t(nu)
        x = self.t(x)
        return self._fm2b(mpm.kelvin_ber, nu, x, scaled)


# 10.8.2 Kelvin function bei

    def kelvin_bei(self, nu, x, scaled):
        '''Kelvin function bei'''
        nu = self.t(nu)
        x = self.t(x)
        return self._fm2b(mpm.kelvin_bei, nu, x, scaled)


# 10.8.3 Kelvin function ker

    def kelvin_ker(self, nu, x, scaled):
        '''Kelvin function ker'''
        nu = self.t(nu)
        x = self.t(x)
        return self._fm2b(mpm.kelvin_ker, nu, x, scaled)


# 10.8.4 Kelvin function kei

    def kelvin_kei(self, nu, x, scaled):
        '''Kelvin function kei'''
        nu = self.t(nu)
        x = self.t(x)
        return self._fm2b(mpm.kelvin_kei, nu, x, scaled)




# 10.8.5 First derivative of Kelvin function ber

    def kelvin_ber_prime(self, nu, x, scaled):
        '''First derivative of Kelvin function ber'''
        nu = self.t(nu)
        x = self.t(x)
        return self._fm2b(mpm.kelvin_ber_prime, nu, x, scaled)


# 10.8.6 First derivative of Kelvin function bei

    def kelvin_bei_prime(self, nu, x, scaled):
        '''First derivative of Kelvin function bei'''
        nu = self.t(nu)
        x = self.t(x)
        return self._fm2b(mpm.kelvin_bei_prime, nu, x, scaled)


# 10.8.7 First derivative of Kelvin function ker

    def kelvin_ker_prime(self, nu, x, scaled):
        '''First derivative of Kelvin function ker'''
        nu = self.t(nu)
        x = self.t(x)
        return self._fm2b(mpm.kelvin_ker_prime, nu, x, scaled)


# 10.8.8 First derivative of Kelvin function kei

    def kelvin_kei_prime(self, nu, x, scaled):
        '''First derivative of Kelvin function kei'''
        nu = self.t(nu)
        x = self.t(x)
        return self._fm2b(mpm.kelvin_kei_prime, nu, x, scaled)










# %% 11 Hypergeometric Function 1_F_1 and related functions

# %%%  11.1 Overview

# 11.1.1 Kummer’s Confluent Hypergeometric Function 1𝐹1

    def hyperg_1f1(self, a, b, x):
        '''Kummer’s Confluent Hypergeometric Function 1𝐹1'''
        a = self.t(a)
        b = self.t(b)
        x = self.t(x)
        return self._fm3(mpm.hyperg_1f1, a, b, x)

# 11.1.2 Regularized Kummer’s Confluent Hypergeometric Function 1𝐹1

    def hyperg_1f1r(self, a, b, x):
        '''Regularized Kummer’s Confluent Hypergeometric Function 1𝐹1'''
        a = self.t(a)
        b = self.t(b)
        x = self.t(x)
        return self._fm3(mpm.hyperg_1f1r, a, b, x)


# 11.1.3 Tricomi’s Confluent Hypergeometric Function 𝑈

    def hyperg_u(self, a, b, x):
        '''Tricomi’s Confluent Hypergeometric Function 𝑈'''
        a = self.t(a)
        b = self.t(b)
        x = self.t(x)
        return self._fm3(mpm.hyperg_u, a, b, x)


# 11.1.4 Generalized Laguerre polynomials, 𝐿𝑚𝑛(𝑥)

    def laguerre_l(self, n, a, x):
        '''Generalized Laguerre polynomials, 𝐿𝑚𝑛(𝑥)'''
        n = self.t(n)
        a = self.t(a)
        x = self.t(x)
        return self._fm3(mpm.laguerre_l, n, a, x)


# 11.1.5 Hermite polynomials (physicist)

    def hermite_h(self, n, x):
        '''Hermite polynomials (physicist)'''
        n = self.t(n)
        x = self.t(x)
        return self._fm2(mpm.hermite_h, n, x)

# 11.1.6 Hermite polynomials (probabilist)

    def hermite_he(self, n, x):
        '''Hermite polynomials (probabilist)'''
        n = self.t(n)
        x = self.t(x)
        return self._fm2(mpm.hermite_he, n, x)




# %%%  11.2 Incomplete gamma functions

# 11.2.1 Lower normalised incomplete gamma function

    def gamma_p(self, a, x):
        '''Lower normalised incomplete gamma function'''
        a = self.t(a)
        x = self.t(x)
        return self._fm2(mpm.gamma_p, a, x)


# 11.2.2 Upper normalised incomplete gamma function

    def gamma_q(self, a, x):
        '''Upper normalised incomplete gamma function'''
        a = self.t(a)
        x = self.t(x)
        return self._fm2(mpm.gamma_q, a, x)


# 11.2.3 Lower non-normalised incomplete gamma function, 𝛾(𝑎, 𝑥)

    def gamma_lower(self, a, x):
        '''Lower non-normalised incomplete gamma function, 𝛾(𝑎, 𝑥)'''
        a = self.t(a)
        x = self.t(x)
        return self._fm2(mpm.gamma_lower, a, x)


# 11.2.4 Upper non-normalised incomplete gamma function, Γ(𝑎, 𝑥)

    def gamma_upper(self, a, x):
        '''Upper non-normalised incomplete gamma function, Γ(𝑎, 𝑥)'''
        a = self.t(a)
        x = self.t(x)
        return self._fm2(mpm.gamma_upper, a, x)


# 11.2.5 Derivative of the incomplete gamma function

    def gamma_p_prime(self, a, x):
        '''Derivative of the incomplete gamma function'''
        a = self.t(a)
        x = self.t(x)
        return self._fm2(mpm.gamma_p_prime, a, x)


# 11.2.6 Inverse of the real lower normalised incomplete gamma function

    def gamma_p_inv(self, a, p):
        '''Returns the Inverse of the real lower normalised incomplete gamma
        function.'''
        a = self.t(a)
        p = self.t(p)
        return self._fm2(mpm.gamma_p_inv, a, p)


# 11.2.7 Inverse of the real upper normalised incomplete gamma function

    def gamma_q_inv(self, a, q):
        '''Returns the Inverse of the real upper normalised incomplete gamma
        function.'''
        a = self.t(a)
        q = self.t(q)
        return self._fm2(mpm.gamma_q_inv, a, q)





# %%%  11.3 Coulomb, Whittaker and parabolic cylinder functions

# 11.6.0 Normalizing Gamow constant for Coulomb wave functions

    def coulombc(self, l, eta):
        '''Normalizing Gamow constant for Coulomb wave functions'''
        l = self.t(l)
        eta = self.t(eta)
        return mp.coulombc(l, eta)


# 11.6.1 Coulomb wave function F

    def coulomb_f(self, l, eta, z):
        '''Coulomb wave function F'''
        l = self.t(l)
        eta = self.t(eta)
        z = self.t(z)
        return self._fm3(mpm.coulomb_f, l, eta, z)


# 11.6.2 Coulomb wave function G

    def coulomb_g(self, l, eta, z):
        '''Coulomb wave function G'''
        l = self.t(l)
        eta = self.t(eta)
        z = self.t(z)
        return self._fm3(mpm.coulomb_g, l, eta, z)

# 11.3.3 Coulomb wave function Hplus

    def coulomb_hplus(self, l, eta, z):
        '''Coulomb wave function Hplus'''
        l = self.t(l)
        eta = self.t(eta)
        z = self.t(z)
        return self._fm3(mpm.coulomb_hplus, l, eta, z)

# 11.3.4 Coulomb wave function Hminus

    def coulomb_hminus(self, l, eta, z):
        '''Coulomb wave function Hminus'''
        l = self.t(l)
        eta = self.t(eta)
        z = self.t(z)
        return self._fm3(mpm.coulomb_hminus, l, eta, z)


# 11.3.5 Whittaker function M

    def whittaker_m(self, k, m, z):
        '''Whittaker function M'''
        k = self.t(k)
        m = self.t(m)
        z = self.t(z)
        return self._fm3(mpm.whittaker_m, k, m, z)

# 11.3.6 Whittaker function W

    def whittaker_w(self, k, m, z):
        '''Whittaker function W'''
        k = self.t(k)
        m = self.t(m)
        z = self.t(z)
        return self._fm3(mpm.whittaker_w, k, m, z)



# 11.3.7 Parabolic cylinder function D

    def pcfd(self, n, z):
        '''Parabolic cylinder function D'''
        n = self.t(n)
        z = self.t(z)
        return self._fm2(mpm.pcfd, n, z)


# 11.3.8 Parabolic cylinder function U

    def pcfu(self, a, z):
        '''Parabolic cylinder function U'''
        a = self.t(a)
        z = self.t(z)
        return self._fm2(mpm.pcfu, a, z)


# 11.3.9 Parabolic cylinder function V

    def pcfv(self, a, z):
        '''Parabolic cylinder function V'''
        a = self.t(a)
        z = self.t(z)
        return self._fm2(mpm.pcfv, a, z)


# 11.3.10 Parabolic cylinder function W

    def pcfw(self, a, z):
        '''Parabolic cylinder function W'''
        a = self.t(a)
        z = self.t(z)
        return self._fm2(mpm.pcfw, a, z)









# %%%  11.4 Error function and related functions


# 11.4.1 Error function erf

    def erf(self, z):
        '''Error function erf'''
        z = self.t(z)
        return self._fm1(mpm.erf, z)


# 11.4.2 Complementary error function erfc

    def erfc(self, z):
        '''Complementary error function erfc'''
        z = self.t(z)
        return self._fm1(mpm.erfc, z)



# 11.4.3 Inverse of the real error function

    def erf_inv(self, prob):
        '''Returns the Inverse of the real error function.'''
        prob = self.t(prob)
        return self._fm1(mpm.erf_inv, prob)


# 11.4.4 Inverse of the real complementory error function

    def erfc_inv(self, prob):
        '''Returns the Inverse of the real complementory error function.'''
        prob = self.t(prob)
        return self._fm1(mpm.erfc_inv, prob)


# 11.4.5 Standard normal density function

    def ndens(self, z):
        '''Returns the Standard normal density function.'''
        z = self.t(z)
        return self._fm1(mpm.ndens, z)
##        print("z:",z)
##        if self.isfinite(z):
##            return self._fm1(mpm.ndens, z)
##        if self.isinf(z):
##            return self.t(0)
##        else:
##            return self.nan

# 11.4.6 Standard normal cumulative distribution function

    def ndis(self, z):
        '''Returns the Standard normal cumulative distribution function.'''
        z = self.t(z)
        return self._fm1(mpm.ndis, z)
##        if self.isfinite(z):
##            return self._fm1(mpm.ndis, z)
##        if self.isinf(z):
##            return self.t(0)
##        else:
##            return self.nan



        return self._fm1(mpm.ndis, z)


# 11.7.7 Standard normal percentage point function

    def ndisx(self, prob):
        '''Returns the Standard normal percentage point function.'''
        prob = self.t(prob)
        return self._fm1(mpm.ndisx, prob)


# 11.3.8 Imaginary error function erfi

    def erfi(self, z):
        '''Imaginary error function erfi'''
        z = self.t(z)
        return self._fm1(mpm.erfi, z)


# 11.4.9 Dawson’s integral

    def dawson(self, z):
        '''Dawson’s integral'''
        z = self.t(z)
        return self._fm1(mpm.dawson, z)


# 11.4.10 Faddeeva function

    def faddeeva(self, z):
        '''Faddeeva function'''
        z = self.t(z)
        return self._fm1(mpm.faddeeva, z)


# 11.4.11 Fresnel sine integral

    def fresnel_s(self, z):
        '''Fresnel sine integral'''
        z = self.t(z)
        return self._fm1(mpm.fresnel_s, z)

# 11.4.12 Fresnel cosine integral

    def fresnel_c(self, z):
        '''Fresnel cosine integral'''
        z = self.t(z)
        return self._fm1(mpm.fresnel_c, z)


# 11.4.13 Owen’s T function

    def owen_t(self, h, a):
        '''Returns Owen’s 𝑇 function via Verified Integration'''
        h = self.t(h)
        a = self.t(a)
        return self._fm2(mpm.owen_t, h, a)






# %%%  11.5 Exponential integrals and related functions

# 11.5.1 Exponential integral E1

    def exp_integral_e1(self, z):
        '''Exponential integral E1'''
        z = self.t(z)
        return self._fm1(mpm.exp_integral_e1, z)


# 11.5.2 Exponential integral Ei

    def exp_integral_ei(self, z):
        '''Exponential integral Ei'''
        z = self.t(z)
        return self._fm1(mpm.exp_integral_ei, z)


# 11.5.3 Logarithmic integral li

    def log_integral(self, z, offset=False):
        '''Logarithmic integral li'''
        z = self.t(z)
        return self._fm1(mpm.log_integral, z)


# 11.5.4 Hyperbolic sine integral shi

    def sinh_integral(self, z):
        '''Hyperbolic sine integral shi'''
        z = self.t(z)
        return self._fm1(mpm.sinh_integral, z)


# 11.5.5 Hyperbolic cosine integral Chi

    def cosh_integral(self, z):
        '''Hyperbolic cosine integral Chi'''
        z = self.t(z)
        return self._fm1(mpm.cosh_integral, z)


# 11.5.6 Exponential integral 𝐸𝑛

    def exp_integral_en(self, n, z):
        '''Exponential integral 𝐸𝑛'''
        n = self.t(n)
        z = self.t(z)
        return self._fm2(mpm.exp_integral_en, n, z)


# 11.5.7 Sine integral si
    def sin_integral(self, z):
        '''Sine integral si'''
        z = self.t(z)
        return self._fm1(mpm.sin_integral, z)


# 11.5.8 Cosine integral Ci

    def cos_integral(self, z):
        '''Cosine integral Ci'''
        z = self.t(z)
        return self._fm1(mpm.cos_integral, z)







# %% 12 Hypergeometric Function 2F1 and 1F2 (and related functions)

# %%%  12.1 Overview

# 12.1.1 Gauss Hypergeometric Function 2𝐹1

    def hyperg_2f1(self, a, b, c, z):
        '''Gauss Hypergeometric Function 2𝐹1'''
        a = self.t(a)
        b = self.t(b)
        c = self.t(c)
        z = self.t(z)
        return self._fm4(mpm.hyperg_2f1, a, b, c, z)


# 12.1.2 Regularized Gauss Hypergeometric Function 2𝐹1

    def hyperg_2f1r(self, a, b, c, z):
        '''Regularized Gauss Hypergeometric Function 2𝐹1'''
        a = self.t(a)
        b = self.t(b)
        c = self.t(c)
        z = self.t(z)
        return self._fm4(mpm.hyperg_2f1r, a, b, c, z)





# %%%  12.2 Chebyshev, Gegenbauer and Jacobi polynomials

# 12.2.1 Chebyshev polynomial of the first kind, 𝑇𝑛(𝑥)

    def chebyshev_t(self, n, z):
        '''Chebyshev polynomial of the first kind, 𝑇𝑛(𝑥)'''
        n = self.t(n)
        z = self.t(z)
        return self._fm2(mpm.chebyshev_t, n, z)


# 12.2.2 Chebyshev polynomial of the second kind, 𝑈𝑛(𝑥)

    def chebyshev_u(self, n, z):
        '''Chebyshev polynomial of the second kind, 𝑈𝑛(𝑥)'''
        n = self.t(n)
        z = self.t(z)
        return self._fm2(mpm.chebyshev_u, n, z)


# 12.2.3 Chebyshev polynomial of the third kind, V
    def chebyshev_v(self, n, z):
        '''Chebyshev polynomial of the third kind, 𝑈𝑛(𝑥)'''
        n = self.t(n)
        z = self.t(z)
        return self._fm2(mpm.chebyshev_v, n, z)


# 12.2.4 Chebyshev polynomial of the fourth kind, W
    def chebyshev_w(self, n, z):
        '''Chebyshev polynomial of the fourth kind, 𝑈𝑛(𝑥)'''
        n = self.t(n)
        z = self.t(z)
        return self._fm2(mpm.chebyshev_w, n, z)


# 12.2.5 Gegenbauer polynomials, 𝐶𝛼𝑛 (𝑥)

    def gegenbauer_c(self, n, a, z):
        '''Gegenbauer polynomials, 𝐶𝛼𝑛 (𝑥)'''
        n = self.t(n)
        a = self.t(a)
        z = self.t(z)
        return self._fm3(mpm.gegenbauer_c, n, a, z)


# 12.2.6 Jacobi polynomials, 𝑃(𝛼,𝛽)𝑛

    def jacobi_p(self, n, a, b, z):
        '''Jacobi polynomials, 𝑃(𝛼,𝛽)𝑛'''
        n = self.t(n)
        a = self.t(a)
        b = self.t(b)
        z = self.t(z)
        return self._fm4(mpm.jacobi_p, n, a, b, z)


# 12.2.7 Zernike radial polynomials

    def zernike_r(self, n, m, r):
        '''Jacobi polynomials, 𝑃(𝛼,𝛽)𝑛'''
        n = int(n)
        m = int(m)
        r = self.t(r)
        return self._fm3(mpm.zernike_r, n, m, r)




# %%%  12.3 Legendre polynomials and related

# 12.3.1 Legendre polynomials / functions, 𝑃𝑙(𝑥)

    def legendre_p(self, n, z):
        '''Legendre polynomials / functions, 𝑃𝑙(𝑥)'''
        n = self.t(n)
        z = self.t(z)
        return self._fm2(mpm.legendre_p, n, z)


# 12.3.2 Associated Legendre polynomials / functions, 𝑃𝑚𝑙 (𝑥)

    def legendre_plm(self, l, m, z):
        '''Associated Legendre polynomials / functions, 𝑃𝑚𝑙 (𝑥)'''
        l = self.t(l)
        m = self.t(m)
        z = self.t(z)
        return self._fm3(mpm.legendre_plm, l, m, z)


# 12.3.3 Associated Legendre function of the second kind, 𝑄𝑙(𝑥)

    def legendre_q(self, l, z):
        '''Associated Legendre function of the second kind, 𝑄𝑙(𝑥)'''
        l = self.t(l)
        z = self.t(z)
        return self._fm2(mpm.legendre_q, l, z)


# 12.3.4 Associated Legendre function of the second kind, 𝑄𝑙(𝑥)

    def legendre_qlm(self, n, m, z):
        '''Associated Legendre function of the second kind, 𝑄𝑙(𝑥)'''
        n = self.t(n)
        m = self.t(m)
        z = self.t(z)
        return self._fm3(mpm.legendre_qlm, n, m, z)


# 12.3.5 Spherical harmonics, 𝑌 𝑚𝑛 (𝜃, 𝜑)

    def spherical_y(self, l, m, theta, phi):
        '''Spherical harmonics, 𝑌 𝑚𝑛 (𝜃, 𝜑)'''
        l = self.t(l)
        m = self.t(m)
        theta = self.t(theta)
        phi = self.t(phi)
        return self._fm4(mpm.spherical_y, l, m, theta, phi)


# 12.3.6 Toroidal harmonics, P

    def toroidal_plm(self, l, m, z):
        '''Associated Legendre function of the second kind, 𝑄𝑙(𝑥)'''
        l = self.t(l)
        m = self.t(m)
        z = self.t(z)
        return self._fm3(mpm.toroidal_plm, l, m, z)


# 12.3.7 Toroidal harmonics, Q

    def toroidal_qlm(self, l, m, z):
        '''Associated Legendre function of the second kind, 𝑄𝑙(𝑥)'''
        l = self.t(l)
        m = self.t(m)
        z = self.t(z)
        return self._fm3(mpm.toroidal_qlm, l, m, z)




# %%%  12.4 Incomplete Beta

# 12.4.1 Non-Normalised incomplete beta function

    def beta_lower(self, a, b, z):
        '''Non-Normalised incomplete beta function'''
        a = self.t(a)
        b = self.t(b)
        z = self.t(z)
        return self._fm3(mpm.beta_lower, a, b, z)


# 12.4.2 Normalised incomplete beta function

    def ibeta(self, a, b, z):
        '''Normalised incomplete beta function'''
        a = self.t(a)
        b = self.t(b)
        z = self.t(z)
        return self._fm3(mpm.ibeta, a, b, z)


# 12.4.3 Derivative of the incomplete beta function

    def ibeta_prime(self, a, b, z):
        '''Derivative of the incomplete beta function'''
        a = self.t(a)
        b = self.t(b)
        z = self.t(z)
        return self._fm3(mpm.ibeta_prime, a, b, z)


# 12.4.4 Real non-normalized upper incomplete beta function

    def beta_upper(self, a, b, z):
        '''beta_upper'''
        a = self.t(a)
        b = self.t(b)
        z = self.t(z)
        return self._fm3(mpm.beta_upper, a, b, z)


# 12.4.5 Real normalized complementory incomplete beta function

    def ibetac(self, a, b, x):
        '''Real normalized complementory incomplete beta function'''
        a = self.t(a)
        b = self.t(b)
        x = self.t(x)
        return self._fm3(mpm.ibetac, a, b, x)


# 12.4.6 Inverse of the real normalised incomplete beta function

    def ibeta_inv(self, a, b, prob):
        '''Returns the Inverse of the real normalised incomplete beta
        function.'''
        a = self.t(a)
        b = self.t(b)
        prob = self.t(prob)
        return self._fm3(mpm.ibeta_inv, a, b, prob)



# 12.4.7 Inverse of the real normalised complementary incomplete beta function

    def ibetac_inv(self, a, b, prob):
        '''Returns the Inverse of the real normalised complementary incomplete
        beta function.'''
        a = self.t(a)
        b = self.t(b)
        prob = self.t(prob)
        return self._fm3(mpm.ibetac_inv, a, b, prob)






# %%%  12.5 Hypergeometric function 1𝐹2

# 12.5.1 Non-regularized hypergeometric function 1𝐹2

    def hyperg_1f2(self, a1, b1, b2, z):
        '''Non-regularized hypergeometric function 1𝐹2'''
        a1 = self.t(a1)
        b1 = self.t(b1)
        b2 = self.t(b2)
        z = self.t(z)
        return self._fm4(mpm.hyperg_1f2, a1, b1, b2, z)


# 12.5.2 Regularized hypergeometric function 1𝐹2

    def hyperg_1f2r(self, a1, b1, b2, z):
        '''Regularized hypergeometric function 1𝐹2'''
        a1 = self.t(a1)
        b1 = self.t(b1)
        b2 = self.t(b2)
        z = self.t(z)
        return self._fm4(mpm.hyperg_1f2r, a1, b1, b2, z)




# %%%  12.6 Scorer functions

# 12.6.1 Scorer function Gi

    def scorer_gi(self, z):
        '''Scorer function Gi'''
        z = self.t(z)
        return self._fm1(mpm.scorer_gi, z)


# 12.6.2 Scorer function Hi(x)

    def scorer_hi(self, z):
        '''Scorer function Hi'''
        z = self.t(z)
        return self._fm1(mpm.scorer_hi, z)


# 12.6.3 Scorer function Gi'(x)

    def scorer_gi_prime(self, z):
        # Missing
        '''Scorer function Gi\' '''
        z = self.t(z)
        return self._fm1(mpm.scorer_gi_prime, z)


# 12.6.4 Scorer function Hi'(x)

    def scorer_hi_prime(self, z):
        # Missing
        '''Scorer function Hi\' '''
        z = self.t(z)
        return self._fm1(mpm.scorer_hi_prime, z)




# %%%  12.7 Struve functions

# 12.7.1 Struve function 𝐻𝜈(𝑥)

    def struve_h(self, n, z):
        '''Struve function 𝐻𝜈(𝑥)'''
        n = self.t(n)
        z = self.t(z)
        return self._fm2(mpm.struve_h, n, z)


# 12.7.2 Struve function 𝐿𝜈(𝑥)

    def struve_l(self, n, z):
        '''Struve function 𝐿𝜈(𝑥)'''
        n = self.t(n)
        z = self.t(z)
        return self._fm2(mpm.struve_l, n, z)


# 21.7.3 Struve function K

    def struve_k(self, n, z):
        '''Struve function K'''
        n = self.t(n)
        z = self.t(z)
        return self._fm2(mpm.struve_k, n, z)


# 12.7.1 Struve function M

    def struve_m(self, n, z):
        '''Struve function M'''
        n = self.t(n)
        z = self.t(z)
        return self._fm2(mpm.struve_m, n, z)





# %%%  12.8 Anger, Weber and Lommel functions

# 12.8.1 Anger function J

    def anger_j(self, n, z):
        '''Anger function J'''
        n = self.t(n)
        z = self.t(z)
        return self._fm2(mpm.anger_j, n, z)


# 12.8.2 Weber function E

    def weber_e(self, n, z):
        '''Weber function E'''
        n = self.t(n)
        z = self.t(z)
        return self._fm2(mpm.weber_e, n, z)


# 12.8.3 Lommel function 𝑆1

    def lommel_s1(self, mu, nu, z):
        '''Lommel function 𝑆1'''
        mu = self.t(mu)
        nu = self.t(nu)
        z = self.t(z)
        return self._fm3(mpm.lommel_s1, mu, nu, z)


# 12.8.4 Lommel function 𝑆2

    def lommel_s2(self, mu, nu, z):
        '''Lommel function 𝑆2'''
        mu = self.t(mu)
        nu = self.t(nu)
        z = self.t(z)
        return self._fm3(mpm.lommel_s2, mu, nu, z)










# %% 16 Inferential statistics

# 16.1 Basic classical statistical tests for 1 sample

# 16.1.1 Student t-test for 1 sample: tests (p-values)

    def student_t_1sample_test(self, n, mean, mu0, std, alpha=0.05, **kwargs):
        '''Returns results for Student’s t-test for 1 sample (tests and CI)'''
        return stat.student_t_1sample_test(self, n, mean, mu0, std, alpha, **kwargs)


    def student_t_1sample_power(self, n, mean, mu0, std, alpha=0.05, **kwargs):
        '''Returns results for Student’s t-test for 1 sample (power)'''
        return stat.student_t_1sample_power(self, n, mean, mu0, std, alpha, **kwargs)


    def student_t_1sample_samplesize(self, mean, mu0, std, alpha=0.05, beta=0.10, **kwargs):
        '''Returns results for Student’s t-test for 1 sample (power)'''
        return stat.student_t_1sample_samplesize(self, mean, mu0, std, alpha, beta, **kwargs)




