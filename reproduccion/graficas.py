"""Figuras reproducibles. Todas las curvas físicas reciben datos ya calculados."""
import numpy as np
from matplotlib.patches import Ellipse, Rectangle
from figuras45 import guardar, AZUL, VERDE, ROJO, ESTILO, plt
from parametros import CARGAS, D, DELTA, SALIDA, R1, R2, K
from simulaciones import db
COLOR = [AZUL, VERDE, ROJO, '#80519c', '#986a00']
TRAZO = ['-', '--', '-.', (0,(4,1,1,1)), ':']


def lienzo(ancho=9, alto=4, n=1, m=1):
    """Crea n×m ejes de ancho y alto en pulgadas, sin alterar datos físicos."""
    return plt.subplots(n,m,figsize=(ancho,alto),layout='constrained')


def estilo(ax, titulo, x, y, limites=None):
    """Rotula los ejes con magnitudes y unidades indicadas. No interpola."""
    ax.set_title(titulo, loc='left', pad=10, color=AZUL)
    ax.set(xlabel=x,ylabel=y)
    if limites is not None:
        ax.set_xlim(*limites)
    ax.spines[['right','top']].set_visible(False)
    ax.grid(color='#dce6eb', lw=.6)


def geometria(dest):
    """Corte esquemático x-z en mm. La elipse indica la orientación, sin perspectiva métrica."""
    f,a=lienzo(9,4.4)
    a.set(xlim=(-2.4,12.2),ylim=(-7,7))
    a.axis('off')
    a.add_patch(Rectangle((2,-5.6),4,11.2,color='#d3efeb'))
    for z in [2,6]:
        a.plot([z,z],[-5.6,5.6],color=VERDE,lw=2)
    a.annotate('',(11.8,0),(-1.4,0),arrowprops={'arrowstyle':'->','color':AZUL})
    a.text(11.7,.4,'z')
    for z,t,c in [(0,'Fuente',AZUL),(8,'Detector',ROJO)]:
        a.add_patch(Ellipse((z,0),1.27,10,edgecolor=c,lw=2.8,fill=False))
        a.text(z,5.55,t,ha='center',color=c,weight='bold')
        a.text(z,-6.1,'%d mm'%z,ha='center')
    for z in (2,6):
        a.text(z,-6.1,'%d mm'%z,ha='center')
    a.text(4,4.5,'Lente',ha='center',weight='bold',color=VERDE)
    a.text(4,2.35,r'$\varepsilon_r=\mu_r$'+'\n'+r'$-1+0.001\,i$',ha='center')
    for u,v,txt in [(0,2,'Δ = 2 mm'),(2,6,'d = 4 mm'),(6,8,'2 mm')]:
        a.annotate('',(v,-2.65),(u,-2.65),arrowprops={'arrowstyle':'<->','color':AZUL})
        a.text((u+v)/2,-2.3,txt,ha='center',fontsize=9, bbox=dict(fc='white' if u!=2 else '#d3efeb',ec='none',pad=1))
    a.text(9.15,2.4,'Plano imagen ideal\nz = 2d',color=ROJO)
    a.text(9.15,-3.8,'Carga R en serie\nReferencia de 50 Ω',color=AZUL,fontsize=10)
    a.text(-2.2,2.3,'Vacío')
    a.text(8.95,.55,'Vacío')
    guardar(f,dest/'fig1')


def mapa(f,ax,x,t,y,niveles,titulo,barra,ticks,ventana=(-50,50)):
    """Isolíneas rellenas vectoriales para x [mm] y t=z/d. Sólo la escala de color es finita."""
    ax.set_title(titulo,loc='left',pad=10)
    m=ax.contourf(x,t,y,levels=niveles,cmap='inferno',extend='both',antialiased=False)
    f.colorbar(m,ax=ax,label=barra,ticks=ticks,pad=.025,aspect=26).solids.set_rasterized(False)
    ax.set(xlabel='x (mm)',ylabel='z/d',xlim=ventana,ylim=(1.6,2.8))
    ax.axhline(2,color='white',lw=.8,ls=(0,(4,5)),alpha=.85)


def resultados(dest, datos, res):
    """Genera gráficos de Hz, flujo, S e I₂, desde matrices con ejes x [mm], z/d.

    datos y res salen de simulaciones.barridos. Todos los logaritmos se
    aplican después de resolver la red. Los dB son de amplitud.
    """
    x,t,H,M,s,sm,sd,curvas,perfiles=datos
    i=len(x)//2
    j=np.argmin(abs(t-2))
    geometria(dest)
    f,ax=lienzo(8.3,4.25)
    mapa(f,ax,x,t,np.log10(abs(H)),np.linspace(-.5,3.5,81),
         'Campo de la fuente sin detector',r'$\log_{10}(|H_z|\,/\,1\,\mathrm{A\,m}^{-1})$',np.arange(-.5,3.51,.5))
    guardar(f,dest/'fig2')
    f,(ax,bx)=lienzo(10.7,4.15,1,2)
    estilo(ax,'a   Comparación con el campo directo','x (mm)',
           r'$\log_{10}(|H_z|\,/\,1\,\mathrm{A\,m}^{-1})$',(-50,50))
    for k,(v,l) in enumerate(zip(perfiles,['0,3d · vacío directo','1,7d · FEM','2,3d · FEM','0,3d · con reflexión'])):
        if k<3: ax.plot(x,np.log10(abs(v)),label=l,color=COLOR[k],ls=TRAZO[k],lw=1.5)
    ax.legend(fontsize=8,frameon=False,loc='upper left')
    estilo(bx,'b   La reflexión en el plano 0,3d','x (mm)',r'$|H_z|$ (A/m)',(-16,16))
    bx.plot(x,abs(perfiles[3]),color=COLOR[3],lw=1.6,label='Total')
    bx.plot(x,abs(perfiles[0]),color=AZUL,lw=1.6,label='Directo')
    bx.legend(fontsize=9,frameon=False)
    guardar(f,dest/'fig3')
    f,ax=lienzo(8.3,4.25)
    mapa(f,ax,x,t,db(s),np.linspace(-70,0,71),'Transmisión con espiras iguales · red reactiva, R = 0 Ω',
         r'$|S_{21}|$ (dB)',np.arange(-70,1,10))
    guardar(f,dest/'fig6')
    f,aa=lienzo(10.7,4.15,1,2)
    mapa(f,aa[0],x,t,db(s),np.linspace(-25,0,51),'a   Adaptación en la red reactiva','dB',np.arange(-25,1,5),(-3,3))
    mapa(f,aa[1],x,t,db(sd),np.linspace(-45,0,46),'b   Radiación y reflexión propias','dB',np.arange(-40,1,10),(-3,3))
    guardar(f,dest/'detalle6')
    f,(a,b)=lienzo(10.8,4,1,2)
    estilo(a,'a   Barrido axial','z/d','Amplitud relativa (dB)',(1.6,2.8))
    for k,(v,label) in enumerate([(s[:,i],r'$|S_{21}|$, R = 0 Ω'),(H[:,i],r'$|H_z|$'),(M[:,i],r'$|M|$'),
                                  (curvas['reactivo',5000][0],r'$|S_{21}|$, R = 5000 Ω')]):
        a.plot(t,db(v/max(abs(v))),color=COLOR[k],ls=TRAZO[k],lw=2,label=label)
    a.axvline(2,c='#8096a0',ls=':',lw=1)
    a.legend(fontsize=8.5,frameon=False,ncol=2,loc='lower left')
    a.set_ylim(-40,1)
    estilo(b,'b   Plano imagen, z = 2d','x (mm)','Amplitud relativa (dB)',(-15,15))
    for k,(v,label) in enumerate([(s[j],r'$|S_{21}|$'),(H[j],r'$|H_z|$'),(M[j],r'$|M|$')]):
        b.plot(x,db(v/max(abs(v))),color=COLOR[k],ls=TRAZO[k],lw=1.8,label=label)
    b.legend(fontsize=9,frameon=False)
    guardar(f,dest/'perfiles6')
    for corriente in [False,True]:
        f,ax=lienzo(8.6,4.45)
        estilo(ax,'Corriente eficaz en la espira receptora' if corriente else
               'Transmisión axial para cinco cargas en serie','z/d',
               r'$|I_2|$ (mA) para 1 W incidente' if corriente else r'$|S_{21}|$ (dB)',(1.6,2.8))
        for k,R in enumerate(CARGAS):
            ss,ii,_,_=curvas['reactivo',R]
            ax.plot(t,abs(ii)*1e3 if corriente else db(ss),label=f'{R} Ω',
                    color=COLOR[k],ls=TRAZO[k],lw=2)
            p=res['picos'][3*k]
            ax.plot(p[2],p[6] if corriente else p[4],'o',ms=4.6,color=COLOR[k],clip_on=False)
        if corriente:
            ax.set_yscale('log')
        else:
            ax.set_ylim(-50,1)
        ax.axvline(2,color='#94a6b0',ls=':',lw=1)
        ax.legend(fontsize=9.5,frameon=False,ncol=2)
        guardar(f,dest/('corriente7' if corriente else 'fig7'))
    f,(a,b)=lienzo(10.6,4.05,1,2)
    estilo(a,'a   Transmisión en el eje','z/d',r'$|S_{21}|$ (dB)',(1.6,2.8))
    estilo(b,'b   Potencia saliente con 1 W incidente','z/d',r'$|b_1|^2+|b_2|^2$ (W)',(1.6,2.8))
    for k,(mod,l) in enumerate([('reactivo','Reactivo'),('mixto','Mixto'),('dinamico','Dinámico')]):
        v,_,w,_=curvas[mod,0]
        a.plot(t,db(v),lw=2,ls=TRAZO[k],color=COLOR[k],label=l)
        b.plot(t,abs(v)**2+abs(w)**2,lw=2,ls=TRAZO[k],color=COLOR[k],label=l)
    b.legend(frameon=False,ncol=3,fontsize=9,loc='lower center')
    a.legend(frameon=False,fontsize=9)
    b.set_ylim(0,1.13)
    guardar(f,dest/'pasividad')
    f,aa=lienzo(10.7,4.1,1,2)
    for k,(mod,l) in enumerate([('mixto','a   Mixto · diagnóstico de actividad'),('dinamico','b   Dinámico · con reacción propia')]):
        ax=aa[k]
        estilo(ax,l,'z/d',r'$|S_{21}|$ (dB)',(1.6,2.8))
        for h,R in enumerate(CARGAS):
            ax.plot(t,db(curvas[mod,R][0]),lw=1.8,ls=TRAZO[h],color=COLOR[h],label=f'{R} Ω')
        ax.legend(frameon=False,ncol=2,fontsize=8.5)
        ax.set_ylim(-50,2)
    guardar(f,dest/'cargas_modelos')


def controles(dest, a, series):
    """Traza errores y convergencia de validacion.estudio, todos adimensionales."""
    modos,malla,cuad,corte,muestreo=series
    f,(p,r)=lienzo(10.7,4.15,1,2)
    estilo(p,'a   Espectro de la losa',r'$q$ (mm$^{-1}$)',r'$|T|$ entre caras',(0,4))
    p.semilogy(a.q/1e3,abs(a.T),color=AZUL,lw=2,label='FEM')
    p.axvline(K/1e3,ls='--',color=ROJO,lw=1.5,label=r'$k_0$')
    p.set_ylim(.06,2200)
    p.legend(frameon=False,fontsize=9)
    estilo(r,'b   Error modal cerca de la resonancia','Elementos o celdas','Error relativo complejo')
    tmp=modos[modos[:,1]==1900]
    for i,lab in enumerate(['Galerkin P1','FDFD']):
        r.loglog(tmp[:,0],tmp[:,i+3],'-o',ms=4,color=COLOR[i],label=lab)
    r.legend(frameon=False,fontsize=9)
    guardar(f,dest/'modos')
    f,aa=lienzo(10.8,7.2,2,2)
    p,r,u,v=aa.flatten()
    estilo(p,'a   Malla longitudinal','Elementos P1','Error relativo global')
    for i,l in enumerate(['T',r'$H_z$','M']):
        p.loglog(malla[:,0],malla[:,i+1],'-o',ms=4,color=COLOR[i],label=l)
    estilo(r,'b   Posición del máximo axial','Elementos P1',r'$|\Delta(z/d)|$')
    r.loglog(malla[:,0],malla[:,5],'-o',ms=4,color=VERDE)
    estilo(u,'c   Integración del flujo','Nodos por panel','Error relativo en M')
    for i,met in enumerate(['gauss','medio']):
        q=np.array([w[1:] for w in cuad if w[0]==met])
        u.semilogy(q[:,0],q[:,3],'-o',ms=4,color=COLOR[i],label=['Gauss','Punto medio'][i])
    estilo(v,'d   Truncamiento evanescente',r'$s_{\max}$','Error relativo global')
    for i,(j,l) in enumerate([(2,r'$H_z$'),(3,'M'),(7,r'$L_{2,\mathrm{din}}$')]):
        v.semilogy(corte[:7,0],corte[:7,j],'-o',ms=4,color=COLOR[i],label=l)
    for ax in [p,u,v]:
        ax.legend(frameon=False,fontsize=9)
    guardar(f,dest/'convergencia')
