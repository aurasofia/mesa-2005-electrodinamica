"""Del flujo complejo a la red. Los modelos se mantienen separados."""
import numpy as np
from scipy.optimize import minimize_scalar
from parametros import W, Z0, D, DELTA, SALIDA, R1, R2
from inductancias import delgada
from sistema_dos_puertos import resolver


def db(y):
    """20 log10 del módulo adimensional, sin limitar amplitudes ni ceros."""
    with np.errstate(divide='ignore'):
        return 20*np.log10(abs(y))


def red(M, R=0., L1=delgada(R1), L2=delgada(R2)):
    """Dos espiras, M y L complejas [H], R en serie [Ω], a1=1 √W RMS.

    Devuelve S21, I2 [A], S11 y menor autovalor de la parte hermítica de
    Z [Ω]. Por defecto sólo L estática real. No se fuerza la pasividad.
    """
    z1, zm, z2 = -1j*W*L1, -1j*W*M, R-1j*W*L2
    I, _, b = resolver(z1, zm, z2, Z0)
    minimo = (z1.real+z2.real-np.hypot(z1.real-z2.real, 2*zm.real))/2
    return b[..., 1], I[..., 1], b[..., 0], minimo


def eje(modos, t, R=0, modelo='reactivo'):
    """S21 en x=0, t=z/d escalar o vector, carga [Ω]. Tres hipótesis.

    'reactivo' usa Re M como reactancia, 'mixto' conserva M con L real,
    'dinamico' incluye radiación y reacción de la losa en la diagonal.
    """
    z = np.atleast_1d(t)*D
    M = modos.evaluar(z, r2=R2)[:, 0]
    if modelo == 'reactivo':
        return red(M.real, R)[0]
    if modelo == 'mixto':
        return red(M, R)[0]
    if modelo == 'dinamico':
        return red(M, R, modos.propia(DELTA)[0], modos.propia(z-SALIDA))[0]
    raise ValueError(modelo)


def pico(modos, R=0, modelo='reactivo', puntos=241):
    """Máximo axial de |S21| para R [Ω] en [1.6,2.8] con extremos.

    puntos de barrido y modelo como en eje. Refina cada máximo interior
    acotando entre vecinos. Devuelve z/d, dB y marca de borde.
    """
    t = np.linspace(1.6, 2.8, puntos)
    y = abs(eje(modos, t, R, modelo))
    opciones = [(y[0], t[0]), (y[-1], t[-1])]
    for j in np.where((y[1:-1] >= y[:-2]) & (y[1:-1] > y[2:]))[0]+1:
        opt = minimize_scalar(lambda a: -abs(eje(modos, a, R, modelo)[0]),
                              bounds=(t[j-1], t[j+1]), method='bounded',
                              options={'xatol': 1e-12})
        if not opt.success:
            raise ArithmeticError(opt.message)
        opciones.append((-opt.fun, opt.x))
    amp, pos = max(opciones)
    return float(pos), float(db(amp)), bool(pos in (t[0], t[-1]))


def abscisas(rapido=False):
    """Coordenadas de lectura x [m], con concentración alrededor del eje.

    La resolución local sigue la variación de S21, sin cambiar el FEM.
    """
    positivo = (np.linspace(0,50,101) if rapido else
                np.r_[np.arange(241)/100, np.arange(25,101)/10, np.arange(51,251)/5])
    return np.r_[-positivo[:0:-1],positivo]*1e-3


def barridos(a, extra, destino, rapido=False):
    """Calcula mapas, curvas, corrientes y balances sin usar Green.

    a son modos de transmisión y extra amplía el corte para reflexión.
    destino recibe CSV con unidades en la cabecera. Devuelve métricas y
    datos complejos para graficar. Las dos redes suplementarias comprueban
    la hipótesis sobre impedancias diagonales, sin ajustar amplitudes.
    """
    from datos import tabla, relativo
    from parametros import CARGAS, MU
    from scipy.special import j0
    x = abscisas(rapido)
    t = np.linspace(1.6, 2.8, 121 if rapido else 481)
    z = t*D
    i0 = len(x)//2
    # Perfiles previos al cálculo bidimensional.
    M0 = a.evaluar(z, r2=R2)[:,0]
    L1, L2 = extra.propia(DELTA)[0], extra.propia(z-SALIDA)
    picos, curvas, filas = [], {}, []
    for R in CARGAS:
        for mod in ('reactivo','mixto','dinamico'):
            origen = extra if mod == 'dinamico' else a
            pos, valor, borde = pico(origen,R,mod)
            picos.append([R,mod,pos,pos*D*1e3,valor,int(borde),
                          1e3*10**(valor/20)/np.sqrt(Z0)])
            if mod=='dinamico':
                mutua = extra.evaluar(z, r2=R2)[:,0]
                s, i, r, minimo = red(mutua,R,L1,L2)
            else:
                mutua = M0 if mod=='mixto' else M0.real
                s, i, r, minimo = red(mutua,R)
            curvas[(mod,R)] = (s,i,r,minimo)
            filas.extend(zip([mod]*len(t),[R]*len(t),t,z*1e3,
                              s.real,s.imag,db(s),i.real,i.imag,abs(i),mutua.real,
                              mutua.imag,minimo,1-abs(s)**2-abs(r)**2))
    tabla(destino,'fig7','modelo,R_ohm,z_d,z_mm,Re_S21,Im_S21,S21_dB,Re_I2_A,Im_I2_A,'
          'abs_I2_A,Re_M_usada_H,Im_M_usada_H,autovalor_min_ohm,potencia_abs_W',filas)
    tabla(destino,'maximos','R_ohm,modelo,z_d,z_mm,S21_dB,borde,abs_I2_mA',picos)
    H, M = a.evaluar(z,x), a.evaluar(z,x,r2=R2)
    s, _, r, _ = red(M.real)
    sm, _, rm, mine = red(M)
    Md = extra.evaluar(z,x,r2=R2)
    sd, _, rd, mind = red(Md,0,L1,L2[:,None])
    # No redondear antes del logaritmo. El límite inferior sólo es de color.
    X, T = np.meshgrid(x*1e3,t)
    def exportar(nombre, cabecera, datos):
        """Escribe el mapa rectangular completo, por bloques, en las unidades indicadas."""
        with (destino/(nombre+'.csv')).open('w') as out:
            out.write('x_mm,z_d,'+cabecera+'\n')
            for fila in zip(X,T,*datos):
                np.savetxt(out,np.column_stack(fila),delimiter=',',fmt='%.11g')
    exportar('fig6','Re_M_H,Im_M_H,Re_S21,Im_S21,S21_dB,mixto_dB,dinamico_dB',
             [M.real,M.imag,s.real,s.imag,db(s),db(sm),db(sd)])
    exportar('fig2','Re_Hz_A_m,Im_Hz_A_m,log10_abs_Hz',[H.real,H.imag,np.log10(abs(H))])
    # Compara el vacío de partida con el campo incidente + reflejado en 0.3d.
    h0 = extra.evaluar(.3*D,x,libre=True)[0]
    h1,h2 = a.evaluar(np.array([1.7,2.3])*D,x)
    hr = (extra.pesos()*extra.B*np.exp(1j*extra.p*(2*DELTA-.3*D)))@j0(np.outer(extra.q,x))
    tabla(destino,'fig3','x_mm,'+','.join(k+v+'_A_m' for k in ['H03_libre','H17','H23','H03_total']
          for v in ['_re','_im']),zip(x*1e3,h0.real,h0.imag,h1.real,h1.imag,h2.real,h2.imag,
                                      (h0+hr).real,(h0+hr).imag))
    tabla(destino,'eje','z_d,z_mm,Re_Hz_A_m,Im_Hz_A_m,Re_M_H,Im_M_H,Re_L2din_H,Im_L2din_H,'
          'Re_L1din_H,Im_L1din_H,S21_dB',zip(t,z*1e3,H[:,i0].real,H[:,i0].imag,M0.real,M0.imag,
          L2.real,L2.imag,np.full(len(z),L1.real),np.full(len(z),L1.imag),db(s[:,i0])))
    j2 = np.argmin(abs(t-2))
    tabla(destino,'transversal','x_mm,S21_2d_dB,S21_pico_axial_dB,Hz_abs_2d_A_m',
          zip(x*1e3,db(s[j2]),db(red(a.evaluar(picos[0][2]*D,x,r2=R2).real)[0][0]),abs(H[j2])))
    def extremo(arr):
        """Primer máximo muestreado de |arr|. Devuelve x [mm], z/d y módulo."""
        j,k = np.unravel_index(abs(arr).argmax(),arr.shape)
        return [float(x[k]*1e3),float(t[j]),float(abs(arr[j,k]))]
    balance = max(np.max(abs(1-abs(c[0])**2-abs(c[2])**2-R*abs(c[1])**2))
                  for (mod,R),c in curvas.items() if mod=='reactivo')
    res = dict(picos=picos,nx=len(x),nz=len(t),max_H=extremo(H),max_S=extremo(s),
               max_mixto=extremo(sm),max_dinamico=extremo(sd),
               err_sim_H=relativo(H,H[:,::-1]),err_sim_S=relativo(s,s[:,::-1]),
               balance_R=float(balance),min_eig_mixto=mine.min(),min_eig_dinamico=mind.min(),
               max_pot_sal_mixto=(abs(sm)**2+abs(rm)**2).max(),
               max_pot_sal_dinamico=(abs(sd)**2+abs(rd)**2).max(),
               H_2d=abs(H[j2,i0]),M_2d_nH=[M0[j2].real*1e9,M0[j2].imag*1e9],
               M_centro_nH=MU*np.pi*R2**2*H[j2,i0].real*1e9,
               error_perfil_23=relativo(h2,h0),
               L1_din_nH=[L1.real*1e9,L1.imag*1e9])
    return res, (x*1e3,t,H,M,s,sm,sd,curvas,(h0,h1,h2,h0+hr))
