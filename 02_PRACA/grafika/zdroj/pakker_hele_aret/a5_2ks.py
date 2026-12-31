# A4 na šírku = 2 × A5 (Badepakken + Kjøkkenpakken), do stojana v obchode. Spustiť po render.js
from pypdf import PdfReader, PdfWriter, Transformation
import os
G=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../'); mm=72/25.4
w=PdfWriter(); p=w.add_blank_page(297*mm,210*mm)
for i,n in enumerate(['badepakken','kjokkenpakken']):
    s=PdfReader(f'{G}{n}_hele_aret_butikk_a4.pdf').pages[0]
    p.merge_transformed_page(s,Transformation().scale(148.5*mm/float(s.mediabox.width),210*mm/float(s.mediabox.height)).translate(i*148.5*mm,0))
w.write(G+'pakker_hele_aret_butikk_2xA5_paa_A4.pdf')
