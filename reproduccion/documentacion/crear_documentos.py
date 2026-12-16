"""Compone la guía, el resumen y el informe con el código de cálculo.

Ejecutar con python3 documentacion/crear_documentos.py tras generar las
figuras normales. Motor local de texto y MathText, sin conexión a internet.
Cada página del original editable inicia con # parte | título. Cada párrafo
ocupa una línea. Se admiten ## subtítulo, > nota, $$ecuación$$, !figura,
| fila de tabla, ~ código y @ etapas de un diagrama. Las cifras del texto
corresponden al caso publicado y deben revisarse si se modifica el modelo.
"""
from pathlib import Path
from functools import lru_cache
from itertools import groupby
from textwrap import wrap
import matplotlib as mpl
mpl.use('Agg')
from matplotlib import pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.font_manager import FontProperties,findfont
from matplotlib.mathtext import MathTextParser
from matplotlib.backends.backend_pdf import PdfPages
from PIL import Image,ImageFont

DOC=Path(__file__).resolve().parent
BASE=DOC.parent
W,H,L=595,842,48
TW=W-2*L
NAVY,TEAL,RUST,FG,MID='#122e46','#006f73','#a2411e','#1c3242','#526b7b'
PALE,TINT='#e6f5f1','#f0f4f7'
SANS,SERIF,MONO='DejaVu Sans','DejaVu Serif','DejaVu Sans Mono'
mpl.rcParams.update({'pdf.fonttype':42,'pdf.compression':7,'mathtext.fontset':'dejavusans'})
PARSER=MathTextParser('path')
PART={'I':'Fundamentos físicos','II':'Derivación y modelos','III':'Galerkin y elementos finitos',
      'IV':'Otros métodos numéricos','V':'Implementación en Python','VI':'Resultados',
      'VII':'Validación y convergencia','VIII':'Preparación de la exposición',
      'A':'Planteamiento y método','B':'Discusión y conclusiones','C':'Anexo de código'}
def hoja():
    """Crea una página A4 en puntos tipográficos."""
    return plt.figure(figsize=(W/72,H/72),facecolor='white')

def caja(f,x,y,w,h,col):
    """Añade fondo rectangular, coordenadas medidas desde arriba en puntos."""
    f.add_artist(Rectangle((x/W,1-(y+h)/H),w/W,h/H,transform=f.transFigure,fc=col,ec='none',zorder=0))

def rotulo(f,x,y,s,tam=11,c=FG,negrita=False,fam=SANS,alinear='left',va='top',math=False):
    """Coloca texto o una fórmula vectorial con tipografía y tamaño indicados."""
    f.text(x/W,1-y/H,s,fontsize=tam,color=c,weight='bold' if negrita else 'normal',
           ha=alinear,va=va,fontfamily=fam,parse_math=math,linespacing=1.3)

@lru_cache(None)
def fuente(fam,bold):
    """Métrica de fuente en una escala de 100 puntos para envolver líneas."""
    return ImageFont.truetype(findfont(FontProperties(family=fam,weight='bold' if bold else 'normal')),100)

@lru_cache(20000)
def ancho(s,tam,fam=SANS,bold=False):
    """Ancho tipográfico estimado en puntos."""
    return fuente(fam,bold).getlength(s)*tam/100

def parrafo(s,tam,width):
    """Separa el original en renglones legibles conservando las palabras."""
    r=[];ln=''; w=0
    for word in s.split():
        k=ancho(word,tam)
        if ln and w+k>width-4:
            r.append(ln); ln=''; w=0
        ln+=(' ' if ln else '')+word
        w+=k+ancho(' ',tam)
    return r+[ln]

@lru_cache(None)
def aspecto(n):
    """Proporción natural de la figura generada por el simulador."""
    with Image.open(BASE/'figuras'/(n+'.png')) as img:
        return img.height/img.width

def grafico(f,n,x,y,w,h):
    """Inserta una figura sin deformarla. El original vectorial se entrega aparte."""
    with Image.open(BASE/'figuras'/(n+'.png')) as img:
        img.thumbnail((1700,1300))
        ax=f.add_axes([x/W,1-(y+h)/H,w/W,h/H])
        ax.imshow(img,aspect='auto',interpolation='none')
        ax.axis('off')

def paginas(archivo):
    """Lee bloques del Markdown editable en orden de publicación."""
    items=[]
    for ln in next(DOC.glob(archivo+'_*md')).read_text(encoding='utf-8').splitlines():
        if not ln.strip():
            continue
        if ln.startswith('# '):
            parte,title=ln[2:].split(' | ',1)
            items.append((parte,title,[]))
        else:
            items[-1][2].append(ln)
    return items

def bloques(lines):
    """Agrupa líneas de tabla, código o diagrama."""
    for key,grupo in groupby(lines,lambda s:s[0] if s[0] in '|~@' else ''):
        if key:
            yield key,[l[2:].strip(' |') if key!='~' else l[2:] for l in grupo]
        else:
            for s in grupo:
                if s.startswith('$$'):yield '$',s[1:-1]
                elif s.startswith('## '):yield '#',s[3:]
                elif s.startswith('> '):yield '>',s[2:]
                elif s.startswith('!'):yield '!',s[1:]
                else:yield 'p',s

@lru_cache(2000)
def formula(s,tam):
    """Mide una ecuación de MathText en puntos."""
    v=PARSER.parse(s,dpi=72,prop=FontProperties(size=tam))
    return v.width,v.height

def interior(f,lines,sz,esp=1.0):
    """Mide o compone los bloques en un marco. Devuelve la posición inferior."""
    y=115.
    for tag,s in bloques(lines):
        if tag in ('p','>'):
            nota=tag=='>'
            fs=sz-.35 if nota else sz
            ln=parrafo(s,fs,TW-(26 if nota else 0))
            paso=fs*1.39*esp
            alto=paso*len(ln)+(17 if nota else 0)
            if f:
                if nota:
                    caja(f,L,y,TW,alto,PALE)
                    caja(f,L,y,2.8,alto,TEAL)
                for j,linea in enumerate(ln):
                    rotulo(f,L+(13 if nota else 0),y+j*paso+(8 if nota else 0),linea,fs,NAVY if nota else FG)
            y+=alto+9*esp
        elif tag=='#':
            fs=min(sz+1.7,(TW-2)/ancho(s,1,SANS,True))
            if f:rotulo(f,L,y+3,s,fs,TEAL,True)
            y+=fs+12*esp
        elif tag=='$':
            fs=sz+2
            w,h=formula(s,fs)
            if w>TW-14:
                fs=fs*(TW-15)/w
                w,h=formula(s,fs)
            if f:rotulo(f,W/2,y+5+h/2,s,fs,NAVY,alinear='center',va='center',math=True)
            y+=h+18*esp
        elif tag=='!':
            ratio=aspecto(s)
            w=min(TW,321/ratio)
            if f:grafico(f,s,(W-w)/2,y,w,w*ratio)
            y+=w*ratio+13
        elif tag=='~':
            fs=min(sz-.8,(TW-23)/(.605*max(map(len,s))))
            h=len(s)*fs*1.36+17
            if f:
                caja(f,L,y,TW,h,TINT)
                for j,ln in enumerate(s):
                    rotulo(f,L+11,y+8+j*fs*1.36,ln,fs,NAVY,False,MONO)
            y+=h+11
        elif tag=='@':
            for j,l in enumerate(s):
                if f:
                    for k,item in enumerate(l.split(' | ')):
                        left=L+k*170
                        caja(f,left,y,157,24,PALE if k==1 else TINT)
                        rotulo(f,left+78.5,y+12,item,9.5,TEAL if k==1 else NAVY,True,alinear='center',va='center')
                        if k<2:rotulo(f,left+163.5,y+12,'→',10,TEAL,alinear='center',va='center')
                y+=28
            y+=8
        elif tag=='|':
            celdas=[[v.strip() for v in fila.split('|')] for fila in s]
            widths=[max(ancho(t,1,SANS,j==0) for j,t in enumerate(col)) for col in zip(*celdas)]
            fs=min(sz-.85,(TW-len(widths)*13)/sum(widths))
            if fs<8:print('REVISAR TABLA',s[0],fs)
            sobra=(TW-sum(widths)*fs)/len(widths)
            for j,fila in enumerate(celdas):
                h=fs+10
                if f:
                    caja(f,L,y,TW,h,NAVY if j==0 else (TINT if j%2 else '#f9fbfc'))
                    left=L
                    for txt,width in zip(fila,widths):
                        rotulo(f,left+6,y+h/2,txt,fs,'white' if j==0 else FG,j==0,va='center')
                        left+=width*fs+sobra
                y+=h
            y+=12
    return y

def etiqueta(parte,doc):
    """Numera por separado el informe autónomo y la guía de aprendizaje."""
    if doc.startswith('Informe'):
        return {'A':'1','VI':'2','VII':'3','B':'4','C':'A'}[parte]
    return parte

def cabecera(f,parte,titulo,num,doc):
    """Foliación y jerarquía de títulos."""
    caja(f,L,31,17,3,TEAL)
    izquierda=etiqueta(parte,doc)+'    /    '+PART[parte].upper()
    if doc=='Resumen de equipo':izquierda='MÉTODOS Y RESULTADOS'
    rotulo(f,L+24,28,izquierda,8.4,TEAL,True)
    rotulo(f,W-L,28,'ELECTRODINÁMICA  II',8.4,MID,True,alinear='right')
    fs=min(22.5,(TW-2)/ancho(titulo,1,SERIF,True))
    rotulo(f,L,57,titulo,fs,NAVY,True,SERIF)
    caja(f,L,94,TW,.75,'#ccdadd')
    caja(f,L,793,TW,.75,'#ccdadd')
    rotulo(f,L,805,'MESA ET AL.   /   2005      •      '+doc.upper(),8.2,MID,True)
    rotulo(f,W-L,803,f'{num:02}',10.2,TEAL,True,alinear='right')

def cerrar(pdf,f):
    """Guarda el folio y libera la gráfica de memoria."""
    pdf.savefig(f,dpi=210)
    plt.close(f)

def pagina(pdf,datos,num,tipo):
    """Elige una tipografía que mantenga completo cada tema en una página."""
    parte,tit,lines=datos
    fs=11.6
    while interior(None,lines,fs)>788 and fs>8.6:
        fs=round(fs-.15,2)
    esp=1.
    while interior(None,lines,fs,esp+.03)<773 and esp<1.115:
        esp+=.03
    f=hoja()
    cabecera(f,parte,tit,num,tipo)
    fin=interior(f,lines,fs,esp)
    if fin>790 or fs<9.7:print('REVISAR',num,tit,fin,fs)
    if fin>792:raise RuntimeError(tit)
    cerrar(pdf,f)

def portada(pdf,doc):
    """Portada con el mapa de transmisión simulado y la referencia principal."""
    f=hoja()
    caja(f,0,0,W,319,NAVY)
    caja(f,L,48,34,3,'#62d7c1')
    rotulo(f,L,69,'ELECTRODINÁMICA II     /     '+doc.upper(),9.2,'#abede2',True)
    rotulo(f,L,113,'Superresolución en',30,'white',True,SERIF)
    rotulo(f,L,156,'una lente plana',30,'white',True,SERIF)
    rotulo(f,L,226,'De las ecuaciones de Maxwell a la transmisión',14,'#e1edfa')
    rotulo(f,L,249,'entre dos espiras a 3 GHz',14,'#e1edfa')
    grafico(f,'fig6',L,351,TW,TW*aspecto('fig6'))
    caja(f,L,642,29,2,TEAL)
    rotulo(f,L,661,'RECONSTRUCCIÓN DE LAS FIGURAS 4 A 7',9.4,TEAL,True)
    rotulo(f,L,688,'F. Mesa, M. J. Freire, R. Marqués y J. D. Baena',11.4,FG)
    rotulo(f,L,710,'Physical Review B 72, 235117 (2005)',11.4,FG)
    rotulo(f,L,732,'DOI 10.1103/PhysRevB.72.235117',10.3,MID)
    caja(f,L,789,TW,.8,'#c9d6dd')
    rotulo(f,L,802,'FÍSICA     /     UNIVERSIDAD NACIONAL DE COLOMBIA',8.3,MID,True)
    cerrar(pdf,f)

def indice(pdf,items,doc):
    """Tabla de contenidos con la página de inicio de cada parte."""
    f=hoja()
    cabecera(f,'I' if items[0][0]=='I' else 'A','Cómo recorrer el documento',2,doc)
    y=127
    for i,(part,tit,_) in enumerate(items):
        if i and items[i-1][0]==part:continue
        caja(f,L,y,TW,36,TINT)
        rotulo(f,L+11,y+11,etiqueta(part,doc),11,TEAL,True)
        rotulo(f,L+66,y+11,PART[part],11.4,NAVY,True)
        rotulo(f,W-L-12,y+11,str(i+3),11,TEAL,True,alinear='right')
        y+=42
    y+=28
    rotulo(f,L,y,'Páginas de consulta rápida',14,NAVY,True,SERIF)
    y+=32
    for j,(_,tit,_) in enumerate(items):
        if tit.startswith(('Cómo comprobar la ecuación','Ejemplo resuelto','Figura 6 ·','Figura 7 ·',
                           'Resumen de equipo · la pregunta','Guion oral · primeros','Preguntas 1 a 4',
                           'La elección de impedancias','Comparar campo')):
            rotulo(f,L,y,tit,10.6,FG)
            rotulo(f,W-L-12,y,str(j+3),10.6,TEAL,True,alinear='right')
            y+=23
    cerrar(pdf,f)

def anexo():
    """Transcribe automáticamente los módulos ejecutables y pruebas con números de línea."""
    items=[]
    archivos=['ejecutar_todo','parametros','sistema_dos_puertos','optimizacion','fem_espectral',
              'fdfd_espectral','espectro_angular','inductancias','simulaciones','green_referencia',
              'datos','fft_control','validacion','figuras45','graficas','tests/test_maxwell','tests/test_puertos']
    for base in archivos:
        lineas=(BASE/(base+'.py')).read_text(encoding='utf-8').splitlines()
        out=[]
        for j,txt in enumerate(lineas):
            txt=txt.replace('ℓ','l').replace('≪','<<').replace('ᵧ','y')
            fragmentos=wrap(txt,93,replace_whitespace=False,drop_whitespace=False) or ['']
            for k,t in enumerate(fragmentos):
                out.append((f'{j+1:3}  ' if k==0 else '     ')+t)
        paginas_n=(len(out)+57)//58
        largo=(len(out)+paginas_n-1)//paginas_n
        for j in range(paginas_n):
            items.append(('C',base+'.py'+(f'   ·   {j+1}/{paginas_n}' if paginas_n>1 else ''),
                          out[j*largo:(j+1)*largo]))
    return items

def generar(filename,doc,items,con_indice=True):
    """Compila un documento a partir de las páginas, en la carpeta de esta fuente."""
    with PdfPages(DOC/filename,metadata={'Title':doc+' • Lente plana de Mesa','Author':'Electrodinámica II'}) as pdf:
        if con_indice:
            portada(pdf,doc)
            indice(pdf,items,doc)
        for j,p in enumerate(items,3 if con_indice else 1):
            if p[0]=='C':
                f=hoja()
                cabecera(f,'C',p[1],j,doc)
                for k,s in enumerate(p[2]):
                    rotulo(f,L,109+11.47*k,s,8.25,TEAL if s[5:].strip().startswith('#') else FG,False,MONO)
                cerrar(pdf,f)
            else:
                pagina(pdf,p,j,doc)
    print(filename,len(items)+2*int(con_indice),'páginas')

if __name__=='__main__':
    intro=paginas('01')+paginas('03')+paginas('02')+paginas('04')
    resultados=paginas('05')+paginas('06')
    cierre=paginas('07')+paginas('08')
    informe=paginas('09')
    generar('Guia_completa_metodos_numericos_Mesa_2005.pdf','Guía de métodos numéricos',intro+resultados+cierre)
    generar('Resumen_equipo.pdf','Resumen de equipo',cierre[:2],False)
    datos=[(a,b,[t for t in lineas if not t.startswith('> En una defensa')]) for a,b,lineas in resultados]
    generar('Informe_Mesa_2005.pdf','Informe de simulación',informe[:3]+datos+informe[3:]+anexo())
