"""Controles independientes de la simulación. La referencia no alimenta los mapas."""
from datos import tabla, relativo
from fft_control import verificar_fft
import numpy as np
from scipy.sparse.linalg import splu, norm, LinearOperator, onenormest
from scipy.interpolate import RegularGridInterpolator
from parametros import K, MU, D, M, E, W, R1, R2, DELTA, SALIDA, HILO, Z0, p0, raiz
from fem_espectral import resolver_modo, csc
from fdfd_espectral import fdfd
from green_referencia import transferencia, impresa_3, green
from espectro_angular import calcular, Modos, disco, regla
from inductancias import delgada, neumann, dinamica
from simulaciones import red, pico, eje, abscisas


def pruebas_modos(dest, mallas):
    """Compara modos TE en mallas de n intervalos. Guarda errores sin unidades.

    Se miden flujos por derivada unilateral de orden dos, independientemente
    de la fila de la matriz. El número de condición 1 es una estimación.
    """
    filas = []
    for n in mallas:
        for q in [0.5*K, 1.2*K, 500., 1500., 1900., 2400.]:
            u, ab, f = resolver_modo(q, n)
            v = fdfd(q, n)
            A = csc(ab)
            B = splu(A, permc_spec='NATURAL')
            inv = LinearOperator(A.shape, matvec=B.solve,
                                 rmatvec=lambda x: B.solve(x, 'H'), dtype=complex)
            cond = norm(A, 1)*onenormest(inv, t=1)
            residuo = np.linalg.norm(A@u-f, np.inf)
            eta = residuo/(norm(A, np.inf)*max(abs(u))+max(abs(f)))
            g = 1j*p0(q)*D
            izquierda = n*(-3*u[0]+4*u[1]-u[2])/(2*M)
            derecha = n*(3*u[-1]-4*u[-2]+u[-3])/(2*M)
            errflujo = max(abs(izquierda-g*(2-u[0])), abs(derecha-g*u[-1]))/(
                abs(g)*max(1, abs(2-u[0]), abs(u[-1])))
            vac = resolver_modo(q, n, 1., 1.)[0]
            rev = resolver_modo(q, n, lado=1)[0]
            ref = transferencia(q)
            # Transmisiones desde extremos opuestos, con excitaciones distintas.
            filas.append([n, q, abs(ref), abs(u[-1]/ref-1), abs(v[-1]/ref-1),
                          abs(v[-1]/u[-1]-1), abs(vac[-1]/np.exp(g)-1), abs(vac[0]-1),
                          errflujo, eta, residuo/max(abs(f)), cond,
                          abs(rev[0]/u[-1]-1), relativo(B.solve(f), u)])
    tabla(dest, 'modos', 'n,q_m_inv,T_abs_ref,err_FEM,err_FDFD,dif_metodos,err_vacio,'
          'reflex_vacio,err_flujos,residuo_escalado,residuo_sobre_b,cond1_est,'
          'err_reciprocidad,dif_LU_CSC_bandas', filas)
    return np.array(filas)


def momentos(a):
    """Devuelve Hz [A/m] y M [H] sobre una retícula de control con I=1 A."""
    z, x = np.array([1.6, 1.8, 2, 2.3, 2.8])*D, np.array([0, .001, .005, .01, .03, .05])
    return a.evaluar(z, x), a.evaluar(z, x, r2=R2)


def estudio(a, extra, n, orden, dest, rapido=False):
    """Verifica Maxwell, cuadratura, truncamiento y muestreo de salida.

    a son trazas FEM a corte 24 y extra amplía a 60 para la reacción propia.
    n elementos y orden de Gauss adimensionales. Devuelve escalares de control
    para el informe y tablas para gráficas. rapido reduce costes sin sustituir FEM.
    """
    mallas = [128, 256, 512, 1024] if rapido else [256, 512, 1024, 2048, 4096, 8192]
    modos = pruebas_modos(dest, mallas)
    verificar_fft(a, dest)
    # Misma cuadratura, física de referencia independiente.
    tr = transferencia(a.q)
    ref = Modos(a.q, a.p, a.w, tr, None)
    hr, mr = momentos(ref)
    t_ref = pico(ref)[0]
    filas = []
    for j in mallas:
        b = a if j == n else calcular(j, orden)
        h, m = momentos(b)
        t = pico(b)[0]
        filas.append([j, relativo(b.T, tr), relativo(h, hr), relativo(m, mr),
                      t, abs(t-t_ref), abs(b.T/tr-1).max()])
    tabla(dest, 'malla', 'n,err_T,err_H,err_M,z_d_pico,err_pico,err_puntual_T_max', filas)
    # Variar una sola aproximación cada vez, sin cambiar de ecuación.
    base = calcular(n, 16 if rapido else 24)
    hb, mb = momentos(base)
    pos = pico(base)[0]
    cuadratura, corte = [], []
    for metodo in ['gauss', 'medio']:
        for o in ([3, 5, 6, 8] if rapido else [2, 4, 6, 8, 12, 16]):
            b = a if o == orden and metodo == 'gauss' else calcular(n, o, metodo=metodo)
            h, m = momentos(b)
            cuadratura.append([metodo, o, len(b.q), relativo(h,hb), relativo(m,mb),
                               abs(pico(b)[0]-pos)])
    tabla(dest, 'cuadratura', 'regla,orden,n_q,err_H,err_M,err_pico', cuadratura)
    for s in [6, 8, 10, 12, 16, 20, 24, 32, 40, 48, 60]:
        # Las fronteras coinciden con paneles completos. La propia converge más lento.
        ix = extra.p.imag*D < s
        b = Modos(*(v[ix] for v in (extra.q, extra.p, extra.w, extra.T, extra.B)))
        h, m = momentos(b)
        hx, mx = momentos(extra)
        lp = b.propia(.1*D)[0]
        corte.append([s, np.hypot(K,s/D), relativo(h,hx), relativo(m,mx),pico(b)[0],
                      lp.real*1e9, lp.imag*1e9, abs(lp/extra.propia(.1*D)[0]-1)])
    tabla(dest, 'corte', 's_max,q_max_m_inv,err_H,err_M,z_d_pico,Re_L2_nH,Im_L2_nH,err_L2', corte)
    # Error del mapa en el entorno del pico. La solución modal es siempre la misma.
    t, x = np.linspace(1.6, 2.8, 157), np.linspace(-.005, .005, 805)
    nodos = np.stack(np.meshgrid(t, x, indexing='ij'), axis=-1)
    target = red(a.evaluar(t*D, x, r2=R2).real)[0]
    mapa = []
    for nx, nz in [(101,61),(201,121),(501,241),(1001,481),(len(abscisas()),481)]:
        ts = np.linspace(1.6,2.8,nz)
        xs = abscisas() if nx==len(abscisas()) else np.linspace(-.05,.05,nx)
        # Sólo hace falta calcular la zona usada al interpolar.
        xs = xs[abs(xs) < .0065]
        s = red(a.evaluar(ts*D,xs,r2=R2).real)[0]
        ip = RegularGridInterpolator((ts,xs),s)
        j = np.argmax(abs(s[:, np.argmin(abs(xs))]))
        mapa.append([nx,nz,min(np.diff(xs))*1000,1.2/(nz-1),ts[j],
                     abs(ts[j]-pico(a)[0]), relativo(ip(nodos),target)])
    tabla(dest,'muestreo_mapa','nx,nz,paso_min_mm,paso_z_d,pico_malla,err_pico_malla,err_interp_S21',mapa)
    # Control independiente por integración espacial del disco coaxial.
    r, w = regla([0, R2], 48, 'gauss')
    z = np.array([1.6, 2., 2.8])*D
    disco_num = MU*a.evaluar(z, r) @ (2*np.pi*r*w)
    disco_esp = a.evaluar(z, r2=R2)[:,0]
    l = np.hypot(z,R1)
    hz_exacto = R1**2*(1-1j*K*l)*np.exp(1j*K*l)/(2*l**3)
    # Segunda derivación de H: integral directa de G, con medida q dq/(2π).
    gj = np.array([np.sum(a.w*(2*a.p/1j)*green(a.q,zj)*disco(a.q,R1)) for zj in z])
    q = np.array([K/2, 1.2*K, 500., 1900., 2400.])
    ge = green(q, 2*D)
    gl = impresa_3(q, 2*D)
    gc = 1j*W*MU**2*M*impresa_3(q,-2*D)
    tabla(dest, 'green_3','q_m_inv,impresa_Re,impresa_Im,convertida_Re_m_inv,convertida_Im_m_inv,'
          'Maxwell_Re_m_inv,Maxwell_Im_m_inv,err_conversion',
          zip(q,gl.real,gl.imag,gc.real,gc.imag,ge.real,ge.imag,abs(gc/ge-1)))
    prop = a.q<K
    absorcion = 1-abs(a.T[prop])**2-abs(a.B[prop])**2
    tabla(dest,'espectro','q_m_inv,p0_re_m_inv,p0_im_m_inv,T_FEM_re,T_FEM_im,B_FEM_re,B_FEM_im,'
          'T_ref_re,T_ref_im,error_abs,absorbancia_solo_prop',
          zip(a.q,a.p.real,a.p.imag,a.T.real,a.T.imag,a.B.real,a.B.imag,tr.real,tr.imag,
              abs(a.T-tr),np.where(prop,1-abs(a.T)**2-abs(a.B)**2,np.nan)))
    lrad = np.sum(a.pesos(R1,R1)[prop]).imag
    sel = modos[modos[:,0]==n]
    h, m = momentos(a)
    res = dict(n=n, orden=orden, n_q=len(a.q), q_res=a.q[np.argmax(abs(a.T))],
               T_max=max(abs(a.T)),err_T=relativo(a.T,tr),err_H=relativo(h,hr),
               err_M=relativo(m,mr),err_flujo=max(sel[:,8]),err_vacio=max(sel[:,6]),
               residuo=max(sel[:,9]),cond_est=max(sel[:,11]),reciprocidad=max(sel[:,12]),
               dif_lu=max(sel[:,13]),err_disco=relativo(disco_num,disco_esp),
               err_H_libre=relativo(a.evaluar(z,libre=True)[:,0],hz_exacto),
               err_green=relativo(a.evaluar(z)[:,0],gj),err_conversion=max(abs(gc/ge-1)),
               absorcion_min=min(absorcion), absorcion_max=max(absorcion),
               Rrad_ohm=W*lrad, err_rad=abs(lrad/dinamica().imag-1),
               pico_ref=t_ref, L_nH=delgada()*1e9, L_reg_nH=neumann().real*1e9,
               x11=W*delgada()/Z0, err_orden_H=relativo(h,hb),err_orden_M=relativo(m,mb),
               err_escala_corte_M=corte[6][3], err_escala_corte_H=corte[6][2])
    return res, (modos,np.array(filas),cuadratura,np.array(corte),np.array(mapa))
