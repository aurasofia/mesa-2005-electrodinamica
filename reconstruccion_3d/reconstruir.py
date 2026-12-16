"""Campos 3D de la espira de Mesa y respuesta del receptor. SI salvo coordenadas en mm.

Las funciones de nucleo son copias sin cambios de la primera implementación.
Se conserva fase hasta el paso de representación. Se usa exp(-iωt), 1 A eficaz
para las funciones de campo y a=(1,0) en √W para obtener S21. R adicional = 0.
"""
from pathlib import Path
import sys
import numpy as np
from scipy.special import j1

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE/'nucleo'))
from parametros import D, K, R1, R2, HILO, SALIDA, DELTA, MU
from espectro_angular import calcular, regla
from inductancias import delgada, dinamica
from simulaciones import red

IM = 2*D*1000
RADIO, HILO_MM = R1*1e3, HILO*1e3


def exterior(r, z):
    """Máscara de los puntos de vacío de la fuente. r y z en mm, admite difusión."""
    return np.hypot(r-RADIO,z) >= HILO_MM-1e-11


def anillo(r, z, orden=12):
    """Hz y Hρ [A/m] en vacío por integral de línea retardada para 1 A.

    r, z son vectores en mm. Se superponen elementos de la corriente
    filiforme a lo largo de φ. (1−ikR) exp(ikR)/R³ proviene de rot A.
    La simetría φ→2π−φ permite integrar en media espira. Los paneles
    aumentan de tamaño al alejarse del punto de máxima proximidad al hilo.
    El interior del metal queda excluido y se guarda como NaN.
    """
    phi,w = regla([0,.04,.12,.4,1.,np.pi],orden,'gauss')
    c = np.cos(phi)
    r,z = np.atleast_1d(r),np.atleast_1d(z)
    hz = np.zeros((z.size,r.size),complex)
    hr = np.zeros_like(hz)
    rho = r[None,:,None]*1e-3
    radio2 = (rho-R1)**2 + 4*rho*R1*np.sin(phi/2)**2
    for j in range(0,len(z),10):
        u = z[j:j+10,None,None]*1e-3
        ell = np.sqrt(radio2 + u*u)
        g = R1/(2*np.pi) * w * (1-1j*K*ell)*np.exp(1j*K*ell)/ell**3
        hz[j:j+10] = (g*(R1-rho*c)).sum(axis=2)
        hr[j:j+10] = (g*u*c).sum(axis=2)
    mask = ~exterior(r[None,:],z[:,None])
    hz[mask] = hr[mask] = np.nan+1j*np.nan
    hr[:,r==0] = 0
    return hz, hr


def transversal(a, r, z, libre=False):
    """Hρ [A/m] en el vacío de salida, por Hankel J₁. r,z absolutos en m.

    Para la onda saliente Ht/Hz=−p₀/q. El promedio de cos φ exp(iqρ cos φ)
    es iJ₁(qρ). La inversión da Hx=Hρ cos φ, Hy=Hρ sin φ y Hφ=0.
    """
    fase = np.exp(1j*np.outer(z if libre else z-D,a.p))
    factor = -1j*a.p/a.q*a.pesos()*(1. if libre else a.T)
    return (fase*factor) @ j1(np.outer(a.q,r))


def calcular_campos(rapido=False):
    """Recupera el volumen cilíndrico complejo. Devuelve datos y espectro base.

    r [mm], z=ζ [mm] respecto de la fuente o de 2d. Matrices (ζ,ρ).
    f=espira libre, i=imagen con placa, v=vacío a la distancia del detector.
    Sr/Sv usan red reactiva. Sd/Sdv añaden respuesta propia dinámica.
    """
    n, o, paso = (1024,6,4) if rapido else (4096,12,1)
    r = np.arange(0,1501,paso)/100
    z = np.arange(-160,321,paso)/100
    rho = r*1e-3
    zabs = (IM+z)*1e-3
    a = calcular(n,o,24)
    b = calcular(2*n,o,60)
    d = dict(r=r,z=z,imagen_mm=IM,n=n,orden=o)
    d['Hf'],d['Rf'] = anillo(r,z)
    for key,libre in [('i',False),('v',True)]:
        d['H'+key] = a.evaluar(zabs,rho,libre=libre)
        d['R'+key] = transversal(a,rho,zabs,libre)
        d['M'+key] = a.evaluar(zabs,rho,r2=R2,libre=libre)
    d['Sr'] = red(d['Mi'].real)[0]
    d['Sv'] = red(d['Mv'].real)[0]
    d['L1'] = b.propia(DELTA)[0]
    d['L2'] = b.propia(zabs-SALIDA)
    d['Md'] = b.evaluar(zabs,rho,r2=R2)
    d['Sd'],_,_,eig = red(d['Md'],0,d['L1'],d['L2'][:,None])
    d['min_ohm_d'] = eig.min()
    lv = delgada()+dinamica()
    d['Sdv'],_,_,eig = red(d['Mv'],0,lv,lv)
    d['min_ohm_v'] = eig.min()
    return d,a


def radial(d, clave, j, rho):
    """Muestrea un plano a ζ[j] para radios rho [mm]. Interpola ambos fasores.

    Fuera del dominio devuelve NaN. Para el borde circular de la espira se
    toma la traza exterior más cercana cuando el otro extremo cae en metal.
    """
    fila = d[clave][j]
    if clave in ('Hf','Rf'):
        ok = np.isfinite(fila)
        v = np.interp(rho,d['r'][ok],fila[ok],left=np.nan,right=np.nan)
        # Evitar que el borde de un lado del alambre se mezcle con el otro.
        jx = np.clip(np.rint(rho/d['r'][1]).astype(int),0,len(fila)-1)
        if not ok.all():
            borde = np.flatnonzero(~ok)
            ii = np.where(jx <= RADIO/d['r'][1],borde[0]-1,borde[-1]+1)
            cerca = (rho > d['r'][borde[0]-1]) & (rho < d['r'][borde[-1]+1])
            v = np.where(cerca,fila[ii],v)
        return np.where(exterior(rho,d['z'][j]),v,np.nan+1j*np.nan)
    return np.interp(rho,d['r'],fila,left=np.nan,right=np.nan)


def plano(d,j,x,y):
    """Reconstruye los vectores complejos y escaneos en el plano XY del índice j.

    x,y vectores [mm]. Devuelve matrices con orden (y,x), H en A/m y S21
    adimensional. La geometría circular evita resolver por separado cada φ.
    """
    X,Y = np.meshgrid(x,y)
    rho = np.hypot(X,Y)
    safe = np.where(rho>0,rho,1)
    out = {}
    for k in ('f','i','v'):
        Hr = radial(d,'R'+k,j,rho)
        out['Hx'+k],out['Hy'+k],out['Hz'+k] = Hr*X/safe,Hr*Y/safe,radial(d,'H'+k,j,rho)
    for key in ('Sr','Sd','Sv','Sdv'):
        out[key] = radial(d,key,j,rho)
    return out


def guardar_xyz(d,destino,rapido=False):
    """Guarda cubos de módulos para visualización, ejes (ζ,y,x), en NPZ.

    Se conservan los fasores completos en campos.npz. El muestreo cartesiano
    sirve para inspección, no para determinar máximos ni FWHM.
    """
    ids = np.arange(0,len(d['z']),4)
    x = np.linspace(-10,10,81 if rapido else 201)
    x2,y2 = np.meshgrid(x,x)
    rho = np.hypot(x2,y2)
    cubos = {}
    for key in ('Hf','Hi','Hv','Sr','Sd','Sv','Sdv'):
        cubos[key] = np.stack([np.abs(radial(d,key,j,rho)).astype('f4') for j in ids])
    np.savez_compressed(destino/'volumenes_xyz.npz',x=x,y=x,zeta=d['z'][ids],
                        z_detector=IM+d['z'][ids],**cubos)


if __name__=='__main__':
    datos,_=calcular_campos()
    np.savez_compressed(BASE/'datos'/'campos.npz',**datos)
    guardar_xyz(datos,BASE/'datos')
