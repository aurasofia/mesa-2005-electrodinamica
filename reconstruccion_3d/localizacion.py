"""Curva de adaptación y anchos relativos que se extraen del volumen de S21."""
from cortes import ESTILO,MAR,COBRE,TINTA,REJILLA,numero,exportar,titulo,pie,simetria
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from scipy.interpolate import CubicSpline


def localizacion(d,res,datos,destino):
    """Compara los picos de los dos modelos y la cresta a partir de los datos FEM."""
    z,r = d['z'],d['r']
    cresta=np.genfromtxt(datos/'cresta_reactiva.csv',delimiter=',',names=True)
    with plt.rc_context(ESTILO):
        f=plt.figure(figsize=(13.5,8.4))
        titulo(f,'Posición del receptor y anchura de la señal',
               'La sección XZ atraviesa el eje. En cada perfil inferior, los dos círculos señalan los cruces de la mitad del máximo de amplitud.',
               '3 GHz    ·    50 Ω')
        mapa=f.add_axes([.081,.555,.445,.272])
        ir=np.flatnonzero(r<=3.6)
        xx=np.r_[-r[ir][:0:-1],r[ir]]
        h=mapa.pcolormesh(xx,z+8,simetria(abs(d['Sr'][:,ir])),cmap='viridis',
                          vmin=0,vmax=1,shading='nearest',rasterized=True)
        mapa.set(xlim=(-3.6,3.6),ylim=(6.4,9.25),ylabel='z del receptor (mm)',xlabel='x (mm)')
        mapa.set_title('a    Cresta de la red reactiva',loc='left',weight='bold',size=12)
        mapa.axhline(8,color='white',lw=1,ls=':')
        c=res['convergencia']
        for s in (-1,1):
            mapa.plot(s*np.r_[cresta['rho_mm'],0],np.r_[cresta['z_mm'],c['reactivo_pico_z_mm']],
                      color='#462540',lw=1.8)
        mapa.plot(0,c['reactivo_pico_z_mm'],'o',ms=6,mec='#462540',mfc='white')
        mapa.text(3.41,8.09,'2d',color='white',ha='right')
        cb=f.colorbar(h,cax=f.add_axes([.537,.555,.012,.272]),format=FuncFormatter(numero))
        cb.set_label('|S₂₁|')
        f.text(.63,.802,'¿Hay un único máximo en 3D?',size=14,weight='bold')
        f.text(.63,.755,'El modelo reactivo alcanza |S₂₁| = 1 cuando',size=11.4)
        f.text(.63,.691,r'$|\mathrm{Re}\,M|=\sqrt{L^2+(Z_0/\omega)^2}\ \simeq\ 20{,}893\ \mathrm{nH}$',size=14,color=MAR)
        f.text(.63,.641,'La curva oscura gira en torno al eje. A z = 6,8 mm\nhay un anillo de máximos de radio 1,60 mm.\nEl punto blanco se obtiene al exigir x = y = 0.',
               fontsize=11.4,va='top',linespacing=1.55)
        f.text(.63,.495,'Con la red dinámica el máximo del barrido\nestá en el eje y alcanza −4,84 dB.',color=COBRE,fontsize=11.4,weight='bold',linespacing=1.4)
        ax1=f.add_axes([.081,.188,.392,.226])
        ax2=f.add_axes([.573,.188,.392,.226])
        ax1.set_title('b    X e Y en el pico axial de cada red',loc='left',weight='bold',size=12)
        ax2.set_title('c    Z sobre el eje de las espiras',loc='left',weight='bold',size=12)
        for ax in (ax1,ax2):
            ax.set(ylim=(-.02,1.08),ylabel='Amplitud relativa',yticks=[0,.25,.5,.75,1])
            ax.grid(True,color=REJILLA)
            ax.axhline(.5,lw=1,color=TINTA,ls=':')
            ax.spines[['right','top']].set_visible(False)
        ax1.set(xlim=(-4,4),xlabel='x o y (mm)')
        ax2.set(xlim=(6.4,10.4),xlabel='z del receptor (mm)',xticks=[6.5,7,7.5,8,8.5,9,9.5,10])
        ax2.axvline(8,lw=1,color=TINTA,ls=':')
        for k,label,color,ls in [('Sr','Reactiva',MAR,'-'),('Sd','Dinámica',COBRE,'--')]:
            m=res['anchos'][k]
            vert=abs(d[k][:,0])/m['Z']['pico']
            diam=CubicSpline(z,abs(d[k]),axis=0)(m['Z']['pico_mm'])/m['XY_pico']['pico']
            for ax,mm,u,a,offset in [(ax1,m['XY_pico'],np.r_[-r[:0:-1],r],simetria(diam),0),
                                      (ax2,m['Z'],z,vert,8)]:
                ancho=f"{mm['fwhm_mm']:.3f}".replace('.',',')
                ax.plot(u+offset,a,ls,lw=2,c=color,label=label+' · '+ancho+' mm')
                ax.plot(np.array([mm['izquierdo_mm'],mm['derecho_mm']])+offset,[.5]*2,
                        'o',mfc='white',mec=color,mew=1.6,ms=6)
        for a in (mapa,ax1,ax2):
            a.xaxis.set_major_formatter(FuncFormatter(numero))
            a.yaxis.set_major_formatter(FuncFormatter(numero))
        for ax in (ax1,ax2):
            ax.legend(loc='upper right',fontsize=8.5,framealpha=.95,edgecolor='none')
        pie(f,'En a se interpola la inductancia mutua y se resuelve la condición de adaptación. En b y c se usa interpolación cúbica y búsqueda de raíces.',
            'Solo b y c se dividen por el máximo propio para medir FWHM. La anchura depende del receptor y no establece la separación de dos fuentes.')
        exportar(f,destino,'12_localizacion')
