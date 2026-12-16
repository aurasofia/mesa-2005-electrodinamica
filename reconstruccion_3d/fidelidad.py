"""Comparación cuantitativa sin realineación de intensidades ni de fases."""
import csv
import numpy as np
from scipy.special import j0
from reconstruir import anillo, exterior, transversal, radial, plano, D,K, IM, R1, HILO_MM, RADIO
from espectro_angular import nodos, Modos


def csv_datos(path, filas):
    """Escribe registros en UTF-8. Conserva los números sin redondeo manual."""
    with path.open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(filas[0]))
        w.writeheader()
        w.writerows(filas)


def trap(x):
    """Pesos de trapecios 1D. Un corte aislado tiene peso unitario."""
    if len(x)==1:
        return np.ones(1)
    w=np.gradient(x)
    w[[0,-1]] *= .5
    return w


def metricas(d,region,clave,ini,fin,R=10.,paso=1):
    """Normas de fasores con medida cilíndrica 2πρ dρ dζ o 2πρ dρ para un plano.

    La comparación es entre H libre a ζ y H del ensayo a 2d+ζ, en A/m.
    No se reajustan ganancia, fase ni foco. Se descarta el metal en ambas.
    """
    r,z=d['r'],d['z']
    ir=np.flatnonzero(r<=R+1e-8)[::paso]
    iz=np.flatnonzero((z>=ini-1e-8)&(z<=fin+1e-8))[::paso]
    sl=np.ix_(iz,ir)
    w=np.outer(trap(z[iz]),2*np.pi*trap(r[ir])*r[ir])
    h=d['Hf'][sl]
    ok=np.isfinite(h)
    w=w[ok]
    f,i=h[ok],d['H'+clave][sl][ok]
    u,v=d['Rf'][sl][ok],d['R'+clave][sl][ok]
    def norma(x):
        """Integral de |x|² sobre el dominio común en mm."""
        return np.sum(w*abs(x)**2)
    error=norma(i-f)
    ref=norma(f)
    prod=np.sum(w*f.conj()*i)
    return dict(region=region,caso='lente' if clave=='i' else 'vacio',ini_mm=ini,fin_mm=fin,
                radio_mm=R,rel_L2_Hz=np.sqrt(error/ref),rel_L2_modulo=np.sqrt(norma(abs(i)-abs(f))/ref),
                rel_L2_vector=np.sqrt((error+norma(u-v))/(ref+norma(u))),
                RMS_dif_A_m=np.sqrt(error/w.sum()),norma_sobre_fuente=np.sqrt(norma(i)/ref),
                solapamiento_Hz=abs(prod)/np.sqrt(ref*norma(i)),fase_global_grados=np.angle(prod,deg=True))


def tablas(d,destino):
    """Compara planos conjugados y regiones de igual profundidad. Guarda CSV y errores."""
    casos=[('volumen',-1.6,3.2),('anterior',-1.6,0),('posterior',0,1.6),
           ('alejado',1.2,3.2),('plano_menos',-1.2,-1.2),('plano_nominal',0,0),('plano_mas',1.2,1.2)]
    filas=[metricas(d,n,c,a,b) for n,a,b in casos for c in ('i','v')]
    csv_datos(destino/'fidelidad.csv',filas)
    niveles=[metricas(d,'volumen','i',-1.6,3.2,paso=p) for p in (8,4,2,1)]
    csv_datos(destino/'convergencia_integral.csv',[dict(paso_mm=p*d['r'][1],**a)
                  for p,a in zip((8,4,2,1),niveles)])
    dep=[metricas(d,'plano',c,x,x) for x in d['z'] for c in ('i','v')]
    csv_datos(destino/'errores_por_plano.csv',dep)
    reg=[metricas(d,'volumen','i',-1.6,3.2,R=r) for r in (6,8,10,12,15)]
    csv_datos(destino/'sensibilidad_radio.csv',reg)
    np.savez_compressed(destino/'error_radial.npz',r=d['r'],zeta=d['z'],
                        dif_lente=d['Hi']-d['Hf'],dif_vacio=d['Hv']-d['Hf'],
                        dif_mod_lente=abs(d['Hi'])-abs(d['Hf']),dif_mod_vacio=abs(d['Hv'])-abs(d['Hf']))
    return filas,dep


def verificar(d, a, destino):
    """Controles independientes del campo vectorial, de la malla y de la fuente libre."""
    r,z=d['r'],d['z']
    ri=np.unique(np.r_[np.arange(0,14.51,.5),4.8,5.2,5.1,4.9,4.78,5.22])
    zz=np.array([-.4,-.2,-.12,0,.12,.2,.4,1.2,2.4])
    h0,b0=anillo(ri,zz,32)
    def err(x,y):
        """Error en norma máxima relativa, fuera del hilo."""
        return float(np.nanmax(abs(x-y))/np.nanmax(abs(y)))
    filas=[]
    for o in (4,6,8,12,16):
        h,b=anillo(ri,zz,o)
        filas.append(dict(orden=o,err_Hz=err(h,h0),err_Hrho=err(b,b0)))
    csv_datos(destino/'convergencia_fuente.csv',filas)
    vz=np.array([1.2,1.6,2.4,3.2])*1e-3
    q,p,w=nodos(16,80)
    control=Modos(q,p,w,None,None)
    he,be=anillo(ri,vz*1000)
    ht=control.evaluar(vz,ri*1e-3,libre=True)
    bt=transversal(control,ri*1e-3,vz,True)
    # ∇·H=0 en el vacío detrás de la cara, contraste por diferencias centradas.
    # Se excluye el eje, donde el término 1/r exige un límite.
    divergencias=[]
    for paso in (8,4,2,1):
        hh=d['Hi'][::paso,::paso]
        rr=d['Ri'][::paso,::paso]
        radio=r[::paso]
        pos=z[::paso]
        dz=np.gradient(hh,pos,axis=0)
        dr=np.gradient(rr*radio,radio,axis=1)
        mask=np.ix_((pos>-1.35)&(pos<2.95),(radio>.5)&(radio<10))
        div=dr[mask]/radio[mask[1]]+dz[mask]
        divergencias.append(dict(paso_mm=radio[1],residuo=np.linalg.norm(div)/np.linalg.norm(dz[mask])))
    csv_datos(destino/'divergencia.csv',divergencias)
    # Control del desplazamiento en dos coordenadas no nulas, sin interpolación radial.
    prueba=[]
    for j in np.linspace(0,len(z)-1,9,dtype=int):
        x,y=np.array([.12,.81,1.35,3.123,5.1,7.1]),np.array([.37,.79,2.11,6.4])
        xy=np.hypot(*np.meshgrid(x,y))
        hh=a.evaluar((IM+z[j])*.001,xy.ravel()*.001).reshape(xy.shape)
        pp=plano(d,j,x,y)
        prueba.append(err(pp['Hzi'],hh))
    # H axial de la espira uniforme, incluye el retardo
    ell=np.hypot(R1,z*1e-3)
    eje=R1**2*(1-1j*K*ell)*np.exp(1j*K*ell)/(2*ell**3)
    hzv,hrv=anillo(r[::50],IM+z[::30])
    controles=dict(err_eje=err(d['Hf'][:,0],eje),err_anillo_Hz=filas[3]['err_Hz'],
                   err_anillo_Hrho=filas[3]['err_Hrho'],err_libre_Hz=err(ht,he),
                   err_libre_Hrho=err(bt,be),err_control_Hz=err(d['Hv'][::30,::50],hzv),
                   err_control_Hrho=err(d['Rv'][::30,::50],hrv),err_interp_Hz=max(prueba),
                   divergencia=divergencias[-1]['residuo'],min_eig_d_ohm=float(d['min_ohm_d']),
                   min_eig_v_ohm=float(d['min_ohm_v']))
    if max(controles[k] for k in ('err_libre_Hz','err_libre_Hrho','err_eje','err_control_Hz',
                                  'err_control_Hrho','err_anillo_Hz','err_anillo_Hrho'))>1e-6:
        raise ArithmeticError(controles)
    if min(d['min_ohm_d'],d['min_ohm_v']) < -1e-7:
        raise ArithmeticError('Autovalor negativo en la red dinámica.')
    return controles


def graficar_errores(d,dep,destino):
    """Desacuerdo absoluto en A/m y relativo en norma de área. Sin dividir por ceros locales."""
    import matplotlib
    matplotlib.use('Agg')
    from matplotlib import pyplot as plt
    from matplotlib.colors import LogNorm
    from matplotlib.ticker import ScalarFormatter
    from matplotlib.patches import Circle
    navy='#122e46'
    x=np.linspace(-10,10,801)
    j=int(np.argmin(abs(d['z']-1.2)))
    rho=np.hypot(*np.meshgrid(x,x))
    fig=plt.figure(figsize=(13.3,8.4))
    fig.text(.055,.949,'Error del campo complejo respecto de la espira aislada',fontsize=19,color=navy,weight='bold')
    fig.text(.055,.905,'Misma corriente de 1 A y mismas coordenadas locales   /   Diferencia puntual en A/m',fontsize=12,color='#496778')
    gs=fig.add_gridspec(2,3,left=.057,right=.913,top=.85,bottom=.178,wspace=.32,hspace=.4,width_ratios=[1,1,1.7])
    fig.patch.set_facecolor('white')
    axs=[]
    cmap=plt.get_cmap('magma').copy()
    cmap.set_bad('#a5bcc4')
    norm=LogNorm(.1,3200)
    for l,clave in enumerate(('Hi','Hv')):
        for c,zeta in enumerate([0.,1.2,None]):
            a=fig.add_subplot(gs[l,c])
            axs.append(a)
            if c<2:
                j=np.argmin(abs(d['z']-zeta))
                dif=abs(radial(d,clave,j,rho)-radial(d,'Hf',j,rho))
                im=a.imshow(dif,origin='lower',extent=(-10,10,-10,10),interpolation='none',norm=norm,cmap=cmap)
                a.set(ylabel='y (mm)',yticks=[-10,-5,0,5,10])
                if not l: a.set_title(['XY   ·   ζ = 0','XY   ·   ζ = +1,2 mm'][c],fontsize=12,weight='bold',color=navy,pad=9)
            else:
                ir=np.flatnonzero(d['r']<=10)
                error=abs(d[clave][:,ir]-d['Hf'][:,ir])
                error=np.hstack([error[:,:0:-1],error])
                a.imshow(error,origin='lower',extent=(-10,10,-1.6,3.2),norm=norm,aspect='auto',cmap=cmap,interpolation='none')
                a.axhline(0,color='white',alpha=.65,lw=1,ls='--')
                a.set(ylabel='ζ (mm)',yticks=[-1.6,0,1.2,2.4,3.2])
                if not l:a.set_title('XZ   ·   y = 0',fontsize=12,weight='bold',color=navy,pad=9)
            a.set(xticks=[-10,-5,0,5,10],xlabel='x (mm)')
            a.tick_params(labelsize=9,colors=navy)
            if c==0:
                a.text(-.38,.5,['CON LENTE','SIN LENTE'][l],transform=a.transAxes,ha='center',va='center',
                       rotation=90,weight='bold',color=navy,fontsize=11)
    cb=fig.colorbar(im,cax=fig.add_axes([.935,.178,.012,.672]),ticks=[.1,1,10,100,1000,3200],extend='min')
    cb.ax.set_yticklabels(['0,1','1','10','100','1000','3200'])
    cb.solids.set_rasterized(False)
    fig.text(.055,.07,'Se calcula |H del ensayo − H de la fuente| con fasores de Hz, mediante Galerkin, Hankel y cuadratura de la espira.',fontsize=11,color=navy)
    fig.text(.055,.039,'El gris excluye el conductor. La línea marca ζ = 0. La escala de color es logarítmica y la posición no se reajusta.',fontsize=11,color=navy)
    for ext in ('png','pdf'):fig.savefig(destino/('05_errores.'+ext),dpi=320)
    plt.close(fig)
    fig,ax=plt.subplots(1,2,figsize=(13,5.35))
    fig.subplots_adjust(left=.08,right=.975,wspace=.26,bottom=.265,top=.79)
    for i,(k,et) in enumerate([('rel_L2_Hz','Error relativo de Hz'),('solapamiento_Hz','Similitud de los perfiles complejos')]):
        for m,col,st in [('lente','#007073','-'),('vacio','#b84620','--')]:
            vals=[a[k] for a in dep if a['caso']==m]
            ax[i].plot(d['z'],vals,c=col,ls=st,lw=2.3,label='Con lente' if m=='lente' else 'Sin lente')
        for z in [-1.2,0,1.2]:
            ax[i].axvline(z,color=navy,alpha=.45,lw=.9,ls=':')
        ax[i].set(xlabel='ζ (mm)',xlim=(-1.6,3.2),xticks=[-1.6,-1.2,0,1.2,2,3.2])
        ax[i].set_title(et,loc='left',fontsize=13,color=navy,weight='bold',pad=12)
        ax[i].set_ylabel('‖H − Hf‖₂ / ‖Hf‖₂' if i==0 else '|⟨Hf, H⟩| / (‖Hf‖₂ ‖H‖₂)')
        ax[i].grid(alpha=.17)
        ax[i].spines[['top','right']].set_visible(False)
        ax[i].legend(frameon=False)
    ax[0].set_yscale('log')
    ax[1].set_ylim(0,1.03)
    fig.text(.055,.935,'Fidelidad en cada plano transversal',fontsize=18,weight='bold',color=navy)
    fig.text(.055,.09,'Integrales de área sobre ρ ≤ 10 mm con pesos 2πρ dρ, excluido el hilo. Las dos curvas usan los mismos planos físicos del detector.',color=navy,fontsize=10.5)
    fig.text(.055,.043,'El error conserva ganancia y fase. La similitud es insensible a un factor complejo global. Uno indica perfiles proporcionales.',color=navy,fontsize=10.5)
    for ext in ('png','pdf'):fig.savefig(destino/('07_fidelidad.'+ext),dpi=320)
    plt.close(fig)
