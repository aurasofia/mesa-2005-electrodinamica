"""Informe con texto vectorial, marcadores y las láminas originales, sin remuestreo.

Ejecutar python3 informe.py después de la simulación completa. La opción
--destino admite una carpeta alternativa de resultados. Los comentarios de
interpretación corresponden exclusivamente a los parámetros de Mesa (2005).
"""
import argparse
from io import BytesIO
from pathlib import Path
import csv,json
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle
from pypdf import PdfReader,PdfWriter,Transformation

W,H=960,735
NAVY='#112d44'
TEAL='#006d70'
INK='#243f54'
SUB='#446175'
PALE='#eaf4f3'
RULE='#bed1d7'
COBRE='#b3441b'
DARK='#081624'
mpl.rcParams.update({'pdf.fonttype':42,'font.family':'DejaVu Sans','font.size':12,
                     'mathtext.fontset':'dejavusans','text.color':INK})
def num(x,dec=3):
    return f'{x:.{dec}f}'.replace('.',',').replace('-','−')

class Informe:
    def __init__(self,base):
        self.base=base
        self.doc=PdfWriter()
        self.res=json.loads((base/'datos/resumen.json').read_text(encoding='utf8'))
        if self.res['rapido']:
            raise ValueError('El informe requiere la simulación completa.')
        self.c=self.res['convergencia']
        self.e={(row['region'],row['caso']):row for row in self.res['errores']}
        self.an=self.res['anchos']
    def t(self,x,y,s,fs=12,color=INK,bold=False,align='left',**kwargs):
        return self.f.text(x/W,1-y/H,s,fontsize=fs,color=color,va='top',ha=align,
                           weight='bold' if bold else 'normal',linespacing=1.46,**kwargs)
    def line(self,x,y,w,c=RULE,lw=.9):
        self.f.add_artist(Line2D([x/W,(x+w)/W],[1-y/H]*2,transform=self.f.transFigure,c=c,lw=lw))
    def rect(self,x,y,w,h,c):
        self.f.add_artist(Rectangle((x/W,1-(y+h)/H),w/W,h/H,color=c,transform=self.f.transFigure,lw=0,zorder=-1))
    def page(self,tema,titulo,oscuro=False):
        self.nombre=titulo
        self.f=plt.figure(figsize=(W/72,H/72),facecolor=DARK if oscuro else 'white')
        self.t(36,17,'MESA ET AL.    /    ELECTRODINÁMICA II        •        '+tema.upper(),10,
               '#95dfd8' if oscuro else TEAL,True)
        self.t(W-36,17,f'{len(self.doc.pages)+1:02}   /   17',10,'#d2e2e9' if oscuro else SUB,True,'right')
        self.line(36,39,W-72,'#2f495d' if oscuro else RULE)
    def title(self,title,sub):
        self.t(36,58,title,26,NAVY,True)
        self.t(37,101,sub,13,SUB)
    def fin(self,n=None,limite=H-9):
        mem=BytesIO()
        self.f.savefig(mem,format='pdf',facecolor=self.f.get_facecolor())
        plt.close(self.f)
        mem.seek(0)
        pg=self.doc.add_page(PdfReader(mem).pages[0])
        if n:
            loc=next((self.base/'figuras').glob(f'{n:02}_*.pdf'))
            art=PdfReader(str(loc)).pages[0]
            a,b=float(art.mediabox.width),float(art.mediabox.height)
            factor=min((W-22)/a,(limite-49)/b)
            pg.merge_transformed_page(art,Transformation().scale(factor).translate(
                (W-factor*a)/2,H-49-(limite-49+factor*b)/2))
        self.doc.add_outline_item(self.nombre,len(self.doc.pages)-1)
    def tabla(self,y,xs,rotulos,rows,alto=34):
        self.rect(36,y,W-72,alto,NAVY)
        for i,(x,s) in enumerate(zip(xs,rotulos)):
            self.t(x,y+(alto-13)/2,s,11.2,'white',True,'right' if i else 'left')
        for j,row in enumerate(rows):
            top=y+(j+1)*alto
            if j%2==0:self.rect(36,top,W-72,alto,'#eef4f6')
            for i,(x,s) in enumerate(zip(xs,row)):
                self.t(x,top+(alto-14)/2,s,12,TEAL if i==0 else INK,i==0,'right' if i else 'left')
        self.line(36,y+(len(rows)+1)*alto,W-72)
    def inicio(self):
        self.page('Comparación tridimensional','Campo y localización de una espira')
        self.title('¿Hasta dónde reproduce la lente el campo de la espira?',
                   'Una espira circular de 5 mm de radio, una placa de 4 mm y un plano imagen teórico a 8 mm del emisor.')
        self.rect(36,141,888,104,PALE)
        self.t(54,156,'La lente recupera detalle transversal. La fidelidad cambia con la profundidad.',16,TEAL,True)
        self.t(54,188,'A 1,2 mm después del plano imagen, el error de la componente axial del campo es del 9,53 %.\nA igual distancia antes del plano llega al 920 %. El campo crece al acercarse a la placa y carece\nde un máximo axial interior. La transmisión entre espiras sí presenta un máximo cerca de 8 mm.',12)
        self.t(36,266,'Dónde recibe más señal una segunda espira',17,NAVY,True)
        self.t(36,297,'Anchuras de amplitud a media altura, en mm. En cada red se toman X e Y en el plano del máximo sobre el eje.',12,SUB)
        filas=[]
        for k,nombre in [('reactivo','Reactiva'),('dinamico','Dinámica')]:
            valores=[self.c[k+'_'+s] for s in ('pico_z_mm','desplazamiento_2d_mm','FWHM_x_mm','FWHM_y_mm','FWHM_z_mm')]
            filas.append([nombre]+[num(x) for x in valores])
        filas.append(['Vacío · reactiva','Sin pico','—',num(self.an['Sv']['XY_0']['fwhm_mm']),num(self.an['Sv']['XY_0']['fwhm_mm']),'—'])
        self.tabla(326,[49,321,488,634,777,906],['Red de dos puertos','z del pico','Δz frente a 8','FWHM X','FWHM Y','FWHM Z'],filas,33)
        self.t(37,472,'En vacío, X e Y se miden a 8 mm. El signo negativo de Δz sitúa el máximo hacia la placa.',11,SUB)
        self.t(36,512,'Dos alcances de la superresolución',16,NAVY,True)
        self.t(36,544,'El plano imagen transmite el 99,43 % de la amplitud de un modo de periodo transversal 5 mm. La referencia\nconvencional λ₀/2 es 49,97 mm a 3 GHz. La señal de una espira conocida se concentra en escalas menores\nen los tres ejes, pero el máximo reactivo se repite fuera del eje. El barrido de una sola espira no demuestra\nque dos fuentes próximas puedan distinguirse en profundidad.',12.6)
        self.line(36,656,888)
        self.t(36,672,'Recorrido    ·    Campo y fidelidad  2–9      /      Transmisión y FWHM  10–14      /      Control y validación  15–17',11,TEAL,True)
        self.t(36,700,'F. Mesa, M. J. Freire, R. Marqués y J. D. Baena, Physical Review B 72, 235117 (2005).   DOI 10.1103/PhysRevB.72.235117',10.5,SUB,
               url='https://doi.org/10.1103/PhysRevB.72.235117')
        self.fin()
    def campo(self):
        self.page('Método del campo','Definición de fuente, imagen y control')
        self.title('Qué dos volúmenes se comparan','La coordenada local ζ fija el registro geométrico antes de calcular los campos. Todas las distancias de la tabla están en mm.')
        self.tabla(139,[50,403,660,906],['Caso','z en el laboratorio','Plano de referencia ζ = 0','Intervalo de z'],
                   [['Espira aislada','ζ','0','−1,6 a +3,2'],['Imagen con lente','8 + ζ','8','6,4 a 11,2'],['Control sin placa','8 + ζ','8','6,4 a 11,2']],31)
        self.t(36,282,'La referencia es el campo exterior de la corriente emisora en vacío. La placa infinita ocupa de z = 2 a 6 mm.\nSe usan εᵣ = μᵣ = −1 + 0,001i, fasores eficaces con exp(−iωt) e I = 1 A. La referencia no incluye la reflexión\nde la placa sobre la fuente. El control conserva la distancia real de propagación y elimina la placa.',12)
        self.t(36,360,'Espira de referencia',15,TEAL,True)
        self.t(36,390,'La integral de línea retardada se toma sobre la espira filiforme. ℓ es la distancia de cada elemento al punto\nde evaluación. Cinco paneles de Gauss con 12 nodos resuelven la parte cercana. Se excluye el interior del hilo.',12)
        self.t(44,437,r'$\mathbf{H}_{f}=\dfrac{I}{4\pi}\oint (1-i k_0\ell)\, e^{i k_0\ell}\,\dfrac{d\mathbf{l}^{\prime}\times(\mathbf{r}-\mathbf{r}^{\prime})}{\ell^3}$',15,NAVY)
        self.t(36,507,'Imagen obtenida por elementos finitos y transformación de Hankel',15,TEAL,True)
        self.t(36,536,'Para cada número de onda transversal q se resuelve Maxwell TE por Galerkin lineal en la placa, con condiciones\nsalientes en ambas caras. T es la transmisión compleja. El factor de disco es Dₐ(q) = 2πa J₁(qa)/q.',12)
        self.t(44,583,r'$H_z(\rho,z)=\int_0^\infty \dfrac{i I q^3 D_a(q)}{4\pi p_0}\, T(q)\,e^{i p_0(z-d)} J_0(q\rho)\,dq,\qquad p_0=\sqrt{k_0^2-q^2},\quad \mathrm{Im}\,p_0\geq 0.$',14,NAVY)
        self.t(36,650,'Para Hρ se sustituye J₀ por −i(p₀/q)J₁. Con ρ = √(x² + y²), se obtiene (Hₓ, Hᵧ) = Hρ (x,y)/ρ y ambos valen cero\nen el eje. La imagen y el control se calculan sin receptor. La misma malla radial sirve para cualquier azimut.',12)
        self.fin()
    def lamina(self,n,tema,nombre,nota=None):
        dark=n in (9,10,11,13)
        self.page(tema+f'    /    Figura {n:02}',nombre,dark)
        if nota:
            self.line(36,646,888)
            self.t(36,661,nota,11.6,INK)
        self.fin(n,638 if nota else H-9)
    def fidelidad(self):
        self.page('Error de campo    /    Figura 07','Fidelidad por plano y en el volumen')
        filas=[]
        for k,lab in [('plano_menos','ζ = −1,2 mm'),('plano_nominal','ζ = 0'),('plano_mas','ζ = +1,2 mm'),
                      ('volumen','Cilindro completo'),('alejado','De +1,2 a +3,2 mm')]:
            filas.append([lab]+[num(100*self.e[k,c]['rel_L2_Hz'],2)+' %' for c in ('lente','vacio')]+
                             [num(100*self.e[k,c]['rel_L2_vector'],2)+' %' for c in ('lente','vacio')])
        self.tabla(449,[49,385,548,729,908],['Región','Hz · lente','Hz · vacío','Vector H · lente','Vector H · vacío'],filas,28)
        self.t(38,637,'El error es la norma L² de la diferencia de fasores dividida por la norma de la referencia en la misma región.\nSe usa la misma máscara del metal y el elemento 2πρ dρ dζ para el volumen. Un valor superior al 100 % puede\nocurrir por exceso de amplitud. La zona entre la placa y el plano imagen domina el error del volumen completo.',11.8)
        self.fin(7,437)
    def banda(self):
        self.page('Resolución transversal    /    Figura 08','Transferencia de modos evanescentes')
        self.rect(36,543,888,148,PALE)
        self.t(54,557,'Qué significa recuperar un periodo de 5 mm',15,TEAL,True)
        self.t(54,590,'Ese modo evanescente llega con amplitud relativa 0,9943 frente a 0,0000436 en el control. Para q mayor,\nla pérdida limita la compensación del decaimiento. El cruce descendente a media amplitud ocurre en\nq = 30,23 k₀, equivalente a un periodo de 3,305 mm. El modelo recupera una banda transversal por encima\nde k₀. El hilo y sus campos próximos también contienen frecuencias más altas, que quedan atenuadas.',12)
        self.fin(8,524)
    def puertos(self):
        self.page('Método de transmisión','Red de dos puertos y máximo en el eje')
        self.title('Por qué aparece un máximo en la transmisión','Se desplaza el centro de una espira receptora de radio 5 mm en X, Y y Z. Ambas espiras permanecen paralelas a la placa.')
        self.t(36,151,'1    El receptor integra el flujo a través de todo su disco',15,TEAL,True)
        self.t(36,184,'Para cada posición se calcula una inductancia mutua compleja M. En el espectro de Hz se incorpora un segundo\nfactor de disco y la permeabilidad del vacío. El receptor promedia el campo con su signo y su fase.',12)
        self.t(46,233,r'$M(x,y,z)=\dfrac{\mu_0}{I_1}\int_{A_2(x,y,z)}H_z\,dA,\qquad S_{21}=\dfrac{2Z_0 Z_{21}}{(Z_{11}+Z_0)(Z_{22}+Z_0)-Z_{12}Z_{21}}.$',15,NAVY)
        self.t(36,304,'2    Al cambiar el acoplamiento, cambia la corriente',15,TEAL,True)
        self.t(36,337,'Se excita el primer puerto con 1 W incidente y el segundo se termina en Z₀ = 50 Ω. La resistencia adicional\nes R = 0 Ω. La red reactiva usa Z₁₁ = Z₂₂ = −iωL y Z₁₂ = Z₂₁ = −iω Re M. La autoinductancia estática se estima\ncon el radio de hilo de 0,2 mm. La potencia transferida primero crece con el acoplamiento y después decrece\nsi se supera la condición de adaptación. Un campo local más intenso puede dar una transmisión menor.',12)
        self.t(36,437,'La red dinámica conserva M compleja. Añade el retardo de la propia espira y el campo reflejado por la placa\na cada término diagonal. La distancia de la receptora a la placa afecta por tanto a su impedancia. El máximo\nse reduce de 0 a −4,84 dB y se desplaza 0,041 mm. Estas son dos hipótesis de red para la misma geometría.',12)
        self.t(36,520,'3    Cómo se calcula la anchura',15,TEAL,True)
        self.t(36,553,'Cada FWHM abarca los dos cruces adyacentes al pico al 50 % de la amplitud, es decir, −6,02 dB relativos.\nEl barrido se interpola con splines cúbicos y se contrasta con raíces de Brent sobre la integral espectral.\nA mitad de potencia, los anchos X = Y y Z pasan a 1,702 y 0,371 mm en la red reactiva, y a 1,951 y 0,562 mm\nen la dinámica. La comparación absoluta entre redes se conserva en los mapas y en los perfiles en dB.',12)
        self.line(36,657,888)
        self.t(36,674,'La transmisión mide el acoplamiento de dos antenas. Restar S₂₁ a un campo en A/m carecería de sentido físico.\nPor eso los mapas de error se calculan entre campos del mismo tipo, con idéntica excitación y unidades.',11.6,NAVY,True)
        self.fin()
    def finlibro(self):
        self.page('Reproducibilidad','Controles, convergencia y uso de los datos')
        self.title('Qué se comprobó y qué queda fuera del modelo','La estabilidad numérica y la fidelidad física de la imagen son preguntas distintas.')
        filas=[]
        with open(self.base/'datos/convergencia_integral.csv',encoding='utf-8') as f:
            integrales=list(csv.DictReader(f))
        with open(self.base/'datos/divergencia.csv',encoding='utf-8') as f:
            for a,b in zip(integrales,csv.DictReader(f)):
                filas.append([num(float(a['paso_mm']),2),num(float(a['rel_L2_Hz']),5),
                              num(float(a['rel_L2_vector']),5),num(float(b['residuo']),7)])
        self.tabla(135,[49,403,631,907],['Paso radial y axial (mm)','Error relativo de Hz','Error relativo de H','Residuo de divergencia'],filas,29)
        self.t(36,298,'Al reducir el paso de 0,02 a 0,01 mm, el error relativo de Hz en el cilindro cambia un 0,13 % respecto de su valor\nfinal. El residuo ‖∇·H‖₂ / ‖∂Hz/∂z‖₂ se calcula por diferencias centradas en el vacío, lejos del eje y de los bordes.',12)
        self.t(36,359,'Controles independientes',15,TEAL,True)
        self.t(36,391,'La integral de la espira y la inversión de Hankel en vacío concuerdan a menos de 5,5 × 10⁻¹⁵ en norma máxima\nrelativa en las posiciones de control del detector. Para la placa se compararon 496 posiciones con la solución\nmodal analítica. Con 4096 elementos, el error máximo normalizado es 3,90 × 10⁻⁵ en Hz y 3,28 × 10⁻⁵ en M.\nLa red dinámica usa 8192 elementos y un corte evanescente de 60 para resolver también la reflexión propia.',12)
        self.t(36,490,'Límites de interpretación',15,TEAL,True)
        self.t(36,521,'El material efectivo es homogéneo e infinito en X e Y. El cálculo supone corriente uniforme, alineación ideal y\nuna sola frecuencia. La discretización del metamaterial, las dimensiones finitas, el ruido y la incertidumbre de\nfabricación quedan fuera del modelo. Una prueba de resolución de dos fuentes requeriría variar su separación.',12)
        self.line(36,608,888)
        self.t(36,624,'Archivos para explorar y reproducir el cálculo',13,NAVY,True)
        self.t(36,652,'El HTML permite girar las dos vistas juntas y consultar cortes. En datos/campos.npz están los fasores de paso\n0,01 mm. El visor usa módulos cada 0,02 mm y los cubos cartesianos usan 0,1 mm en X e Y y 0,04 mm en ζ.\nEl archivo README.md contiene los comandos, el significado de las variables y la referencia bibliográfica.',11.7)
        self.fin()
    def guardar(self):
        self.inicio()
        self.lamina(9,'Campo','Fuente e imagen en tres dimensiones')
        self.lamina(13,'Campo','Módulo del vector magnético')
        self.campo()
        self.lamina(1,'Campo','Cortes del campo y control en vacío')
        self.lamina(3,'Campo','Perfiles de la fuente, la imagen y el vacío',
            'A ζ = 0, el máximo de la fuente está junto al hilo y la cresta de la imagen en ρ = 3,774 mm. El ancho de 2,143 mm\ncorresponde solo al lóbulo central de la imagen. En ζ = +1,2 mm las crestas tienen radios de 3,651 y 3,316 mm.')
        self.lamina(5,'Diferencias','Error espacial de los fasores',
            'En la fuente, los armónicos evanescentes decaen a ambos lados como exp(−α|ζ|), con α = Im p₀. En el vacío de salida\nvarían como exp(−αζ) respecto de la imagen. Hacia la placa crecen y aparecen oscilaciones sin equivalente en la fuente.')
        self.fidelidad()
        self.banda()
        self.puertos()
        self.lamina(10,'Transmisión','Volúmenes del barrido de la antena')
        self.lamina(2,'Transmisión','Cortes de transmisión')
        self.lamina(4,'Transmisión','Comparación entre campo y transmisión',
            'En una ventana ampliada de ±10 mm la espira aislada tiene FWHM axial de 7,850 mm. El campo con lente alcanza su mayor\nvalor axial en el borde z = 6,4 mm. No se le asigna FWHM axial ni desplazamiento de foco. En vacío tampoco hay foco interior.')
        self.lamina(12,'Localización','Cresta reactiva y cruces de media amplitud',
            'En la red dinámica, las anchuras transversal y longitudinal son el 5,52 % y el 1,92 % de λ₀/2. Esta escala de difracción\nsirve de referencia convencional. El ancho axial de la respuesta de un receptor depende del acoplamiento y de su carga.')
        self.lamina(11,'Control','Comparación con y sin metamaterial')
        self.lamina(6,'Pruebas numéricas','Refinamiento de malla, integración y corte',
            'Las mayores diferencias frente a la referencia en la posición y los anchos son 1,43 × 10⁻⁷ mm en la red reactiva\ny 1,51 × 10⁻⁵ mm en la dinámica. El cambio de modelo de impedancia tiene un efecto mucho mayor que el refinamiento.')
        self.finlibro()
        self.doc.add_metadata({'/Title':'Campo y localización tridimensional en una lente de metamaterial',
                               '/Subject':'Simulación de las espiras de Mesa et al. (2005) · 3 GHz'})
        assert len(self.doc.pages)==17
        with open(self.base/'Informe_3D_Mesa.pdf','wb') as f:self.doc.write(f)
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--destino',type=Path,default=Path(__file__).resolve().parent)
    Informe(parser.parse_args().destino).guardar()
