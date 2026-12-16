"""Comprobación cartesiana auxiliar de la inversa de Fourier (2) con trazas FEM."""
import numpy as np
from scipy.interpolate import CubicSpline
from parametros import D, K, MU, R1, R2, p0
from espectro_angular import disco
from datos import relativo, tabla


def cartesiana(a, n, h=.0005):
    """Campo Hz [A/m] para 1 A y mutua [H] a z=2d, en 51 abscisas positivas.

    a es el espectro FEM de corte s=24, n el número de puntos por eje y
    h [m] el paso espacial. Interpola T compleja en q, sin usar J0. Integra
    por rectángulos en kx,ky y aplica ifft2. Supone periodicidad n*h.
    """
    k = 2*np.pi*np.fft.fftfreq(n,d=h)
    # Se elimina sólo la fracción de panel posterior al último nodo de Gauss.
    # Así queda prohibido extrapolar T fuera del dominio muestreado.
    interpolar = CubicSpline(a.q, a.T, extrapolate=False)
    H = np.zeros((n,n),complex)
    F = np.zeros_like(H)
    for j in range(0,n,32):
        q = np.hypot(k[j:j+32,None],k[None,:])
        ix = (q <= a.q[-1]) & (q > 0)
        qq = q[ix]
        b = p0(qq)
        if np.any(b == 0) or np.any(qq < a.q[0]):
            raise ValueError('Se requiere otra caja para muestrear el punto rasante.')
        H[j:j+32][ix] = 1j*qq**2*disco(qq,R1)*interpolar(qq)*np.exp(1j*b*D)/(2*b)
        F[j:j+32][ix] = H[j:j+32][ix]*MU*disco(qq,R2)
    # fftfreq coloca el origen en (0,0). La inversa incluye 1/n².
    return np.fft.ifft2(H)[0,:51]/h**2, np.fft.ifft2(F)[0,:51]/h**2


def verificar_fft(a, dest):
    """Contrasta (2) cartesiana y Hankel con la misma T FEM a z=8 mm.

    a es la solución FEM principal. Guarda errores complejos normalizados
    para 0 a 25 mm, paso de 0,5 mm. Devuelve filas de errores sin unidades.
    """
    h = .0005
    x = np.arange(51)*h
    H = a.evaluar(2*D,x)[0]
    M = a.evaluar(2*D,x,r2=R2)[0]
    filas = []
    for n in (128,256,512,768,1024):
        hh,mm = cartesiana(a,n,h)
        filas.append([n,n*h,2*np.pi/(n*h),relativo(hh,H),relativo(mm,M)])
    tabla(dest,'fft','n,L_m,paso_k_m_inv,err_H,err_M',filas)
    tabla(dest,'fft_perfil','x_mm,H_fft_re_A_m,H_fft_im_A_m,H_rad_re_A_m,H_rad_im_A_m,'
          'M_fft_re_H,M_fft_im_H,M_rad_re_H,M_rad_im_H',
          zip(x*1000,hh.real,hh.imag,H.real,H.imag,mm.real,mm.imag,M.real,M.imag))
    return filas
