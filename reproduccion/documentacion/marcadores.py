"""Añade navegación lateral opcional a los PDF ya compuestos. Requiere pypdf."""
from pathlib import Path
from pypdf import PdfReader, PdfWriter


def marcar(ruta):
    """Agrupa los títulos de las páginas de una guía o informe en el índice PDF."""
    reader=PdfReader(ruta)
    writer=PdfWriter()
    writer.append(reader,import_outline=False)
    writer.add_metadata({'/Title':reader.metadata.title, '/Author':'Electrodinámica II'})
    writer.add_outline_item('Portada',0)
    writer.add_outline_item('Contenido',1)
    ultimo=''
    for i,pagina in enumerate(reader.pages[2:],2):
        titulo=pagina.extract_text().splitlines()
        parte=titulo[0].split('ELECTRODINÁMICA')[0].strip().replace('    /    ','  ·  ')
        if parte!=ultimo:
            padre=writer.add_outline_item(parte,i,is_open=False)
            ultimo=parte
        writer.add_outline_item(titulo[1].strip(),i,parent=padre)
    tmp=ruta.with_suffix('.tmp')
    writer.write(tmp)
    tmp.replace(ruta)


if __name__=='__main__':
    for nombre in ('Guia_completa_metodos_numericos_Mesa_2005.pdf','Informe_Mesa_2005.pdf'):
        marcar(Path(__file__).resolve().parent/nombre)
