from fpdf import FPDF
import pandas as pd

pdf = FPDF(orientation='P', unit='mm', format='A4')

pdf.add_page()

pdf.set_font(family='Times', style='B', size=12)
pdf.cell(w=0, h=12, txt='Hello World!', align='L', ln=1)
pdf.set_font(family='Times', style='B', size=10)
pdf.cell(w=0, h=12, txt='Hi World!', align='L', ln=1)

pdf.add_page()

pdf.set_font(family='Times', style='B', size=12)
pdf.cell(w=0, h=12, txt='Hello World!', align='L', ln=1)
pdf.set_font(family='Times', style='B', size=10)
pdf.cell(w=0, h=12, txt='Hi World!', align='L', ln=1)

pdf.output("output.pdf")