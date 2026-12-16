"""Renderiza volúmenes e isosuperficies con el integrador de rayos del visor."""
import base64
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import numpy as np
import matplotlib as mpl
mpl.use('Agg')
from matplotlib import pyplot as plt
from matplotlib.patches import Ellipse
from matplotlib.colors import Normalize
from reconstruir import BASE

BG='#081624'
BLANCO='#ecf7fc'
CIAN='#91e2dc'
GRIS='#a7c0d0'


def colores(nombre):
    """Tabla de color sRGB de 256 niveles, magma para campo o viridis para S."""
    return (mpl.colormaps[nombre](np.arange(256))[:,:3]*255).round().astype(int).ravel().tolist()


def preparar(d,sub=1):
    """Magnitudes lineales en malla (ζ,ρ), con opción de decimación para el navegador."""
    def m(x):
        """Submuestreo regular de los módulos calculados. No alisa ni cambia la amplitud."""
        return np.asarray(abs(x[::sub,::sub]),dtype='<f4')
    datos={k:m(d[k]) for k in ['Hf','Hi','Hv','Sr','Sd','Sv','Sdv']}
    for k in 'fiv':
        datos['V'+k]=m(np.hypot(abs(d['H'+k]),abs(d['R'+k])))
    if sub>1:
        for k in 'iv':
            datos['E'+k]=m(d['H'+k]-d['Hf'])
    nz,nr=datos['Hf'].shape
    return datos,dict(grid=dict(nr=nr,nz=nz,h=float(d['r'][sub])),h=colores('magma'),s=colores('viridis'))


def html(d,destino):
    """Empaqueta el visor autosuficiente. Los datos binarios se incrustan sin CDN."""
    sub=2
    arr,job=preparar(d,sub)
    job['campos']={k:base64.b64encode(v.tobytes()).decode('ascii') for k,v in arr.items()}
    carpeta=BASE/'visor'
    template=(carpeta/'plantilla.html').read_text(encoding='utf-8')
    final=template.replace('/*__MOTOR__*/',(carpeta/'motor.js').read_text(encoding='utf-8'))
    final=final.replace('/*__DATOS__*/',json.dumps(job,separators=(',',':')))
    (destino/'Mesa_3D_interactivo.html').write_text(final,encoding='utf-8')


def ajustar(ax,r,theta,w,h):
    """Escala y perímetro cilíndrico de referencia en proyección ortográfica [mm]."""
    s,c=np.sin(np.radians(theta)),np.cos(np.radians(theta))
    escala=min(w*.435/r,h*.395/(r*abs(s)+2.4*c))
    x0,y0=w/2,h/2
    for z in (-1.6,3.2):
        ax.add_patch(Ellipse((x0,y0+(z-.8)*c*escala),2*r*escala,2*r*s*escala,
                          facecolor='none',lw=.65,edgecolor=GRIS,alpha=.47))
    for k in (-1,1):
        ax.plot([x0+k*r*escala]*2,[y0-2.4*c*escala,y0+2.4*c*escala],
                color=GRIS,lw=.6,alpha=.47)
    # Proyección de la sección diametral y barra horizontal sin escorzo.
    u=5 if r>5 else 2
    ax.plot([w*.055,w*.055+escala*u],[.048*h]*2,c=BLANCO,lw=2)
    ax.text(w*.055+escala*u+12,.048*h,f'{u} mm',va='center',fontsize=10,color=BLANCO)
    ax.text(.95*w,.048*h,'ζ ↑',va='center',ha='right',color=GRIS,fontsize=11)


def lamina(carpeta,frames,nombre,rotulos,tit,nota,subt,contenido,figs):
    """Cuatro paneles en escala común por fila. Guarda PNG de 320 ppp y PDF."""
    fig=plt.figure(figsize=(13.5,10.65),facecolor=BG)
    fig.text(.046,.948,tit,color=BLANCO,weight='bold',fontsize=21)
    fig.text(.046,.908,subt,color=GRIS,fontsize=12)
    for k,lab in enumerate(rotulos):
        fig.text(.27+.465*k,.862,lab,fontsize=14,color=CIAN,ha='center',weight='bold')
    for i,c in enumerate(frames):
        fila,col=divmod(i,2)
        h,w=c['h'],c['w']
        im=np.fromfile(carpeta/(c['name']+'.rgba'),dtype=np.uint8).reshape(h,w,4)
        y=.525-.348*fila
        ax=fig.add_axes([.047+.465*col,y,.448,.333])
        ax.imshow(im[::-1],origin='lower',extent=(0,w,0,h),interpolation='none')
        ax.set(xlim=(0,w),ylim=(0,h))
        ax.axis('off')
        ajustar(ax,c['R'],c['theta'],w,h)
        if col==0:
            fig.text(.025,y+.165,contenido[fila],rotation=90,va='center',ha='center',color=GRIS,fontsize=10.8,weight='bold')
    for i,campo in enumerate([frames[0]['campo'],frames[2]['campo']]):
        if i==1 and campo==frames[0]['campo']:continue
        doble=frames[0]['campo']!=frames[2]['campo']
        cbax=fig.add_axes([.09+.465*i if doble else .232,.142,.36 if doble else .536,.011])
        escala=Normalize(0,3.5) if campo else Normalize(-60,0)
        cmap='magma' if campo else 'viridis'
        b=fig.colorbar(mpl.cm.ScalarMappable(norm=escala,cmap=cmap),cax=cbax,orientation='horizontal')
        b.outline.set_visible(False)
        b.ax.tick_params(colors=GRIS,labelsize=9,length=2)
        if campo:
            b.set_ticks([0,1,2,3,3.5],labels=['1','10','100','1000','3162'])
        etiqueta='Color local de |H| (A/m)' if frames[0]['key']=='Vf' else 'Color local de |Hz| (A/m)'
        b.set_label(etiqueta if campo else 'Color local de |S₂₁| (dB)',color=BLANCO,fontsize=10)
    fig.text(.046,.051,nota[0],color=BLANCO,fontsize=11)
    fig.text(.046,.023,nota[1],color=GRIS,fontsize=10.6)
    for ext in ('png','pdf'):
        fig.savefig(figs/(nombre+'.'+ext),dpi=320,facecolor=BG)
    plt.close(fig)


def laminas(d,figs,rapido=False):
    """Lanza el mismo motor JS del HTML sin navegador. Requiere Node.js solo aquí."""
    node=shutil.which('node')
    if not node:
        raise RuntimeError('Se necesita Node.js para las láminas 09 a 11 y 13. Con --sin-laminas solo se omiten estas copias estáticas.')
    arr,job=preparar(d)
    frames=[]
    for key,modo in [('Hf','vol'),('Hi','vol'),('Hf','iso'),('Hi','iso'),
                     ('Sr','vol'),('Sd','vol'),('Sr','iso'),('Sd','iso'),
                     ('Hv','vol'),('Sv','vol'),
                     ('Vf','vol'),('Vi','vol'),('Vf','iso'),('Vi','iso')]:
        campo=key.startswith(('H','V'))
        frames.append(dict(name=key+'_'+modo,key=key,modo=modo,phi=-60,
                         theta=25 if campo else 19,R=10 if campo else 4,
                         w=720 if rapido else 1800,h=420 if rapido else 1050,
                         campo=campo,iso=160 if campo else .5,corte=(not campo and modo=='iso'),zoom=1.,
                         ganancia=1.,paso=(.045 if rapido else .018) if modo=='vol' else (.03 if rapido else .011)))
    job['frames']=frames
    with tempfile.TemporaryDirectory() as tmp:
        path=Path(tmp)
        for k,v in arr.items():v.tofile(path/(k+'.f32'))
        (path/'trabajo.json').write_text(json.dumps(job),encoding='utf-8')
        subprocess.run([node,str(BASE/'visor'/'placas.js'),tmp],check=True)
        lamina(path,frames[:4],'09_volumen_H',['Espira aislada   ·   z = ζ','Imagen con lente   ·   z = 8 mm + ζ'],
               'Campo magnético de la fuente y de la imagen',
               ['Fasores de Hz para 1 A. Arriba se integra color y opacidad a lo largo de cada rayo. Abajo se muestra el primer cruce del nivel.',
                'La espira se integra por cuadratura y la lente por Galerkin y Hankel. La imagen presenta anillos y un crecimiento hacia la placa.'],
               'Radio de 10 mm    /    ζ de −1,6 a +3,2 mm    /    Elevación de 25°    /    Misma escala logarítmica y opacidad',
               ['VOLUMEN','NIVEL   ·   160 A/m'],figs)
        lamina(path,frames[4:8],'10_volumen_S',['Red reactiva','Red dinámica'],
               'Localización de la espira mediante la transmisión',
               ['El escaneo calcula el flujo en todo el disco y resuelve los puertos con R = 0 Ω. El color indica la señal local antes de la composición.',
                'El nivel común equivale a −6,02 dB absolutos. Se retira la mitad y < 0 en las superficies para mostrar su interior.'],
               'Radio de 4 mm    /    ζ de −1,6 a +3,2 mm    /    Elevación de 19°    /    z del detector = 8 mm + ζ',
               ['VOLUMEN','NIVEL   ·   0,5'],figs)
        lamina(path,[frames[1],frames[8],frames[4],frames[9]],'11_control',['Con lente','Vacío en todo el trayecto'],
               'Qué cambia al retirar la placa',
               ['Se mantiene el receptor en las mismas coordenadas. En vacío se usa la propagación saliente y se conserva la misma red reactiva.',
                'Las escalas coinciden por fila. En el control la señal decrece sobre el eje. La lente refuerza el espectro evanescente.'],
               'Misma cámara y ley de opacidad en cada fila    /    z entre 6,4 y 11,2 mm    /    Fuente en z = 0',
               ['|Hz|   ·   1 A','|S₂₁|   ·   R = 0 Ω'],figs)

        lamina(path,frames[10:14],'13_vector_H',['Espira aislada   ·   z = ζ','Imagen con lente   ·   z = 8 mm + ζ'],
               'Módulo del campo magnético vectorial',
               ['La cuadratura de la espira y la inversión de Hankel dan las componentes complejas. Se representa |H| = √(|Hz|² + |Hρ|²) para 1 A.',
                'La componente radial rellena mínimos de |Hz|. El anillo de la fuente y las superficies de la imagen conservan distintas formas.'],
               'Radio de 10 mm    /    ζ de −1,6 a +3,2 mm    /    Elevación de 25°    /    Escala común con la figura 09',
               ['VOLUMEN','NIVEL   ·   160 A/m'],figs)
