import sqlite3
import pandas as pd
from fpdf import FPDF
from config import DB_PATH

def exportar_para_csvpdf():
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query("SELECT * FROM telemoveis", conn)
    conn.close()
    df.to_csv('telemoveis.csv', index=False)
    pdf = FPDF(orientation='L')
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=12)
    pdf.set_font("Arial", 'B', 14)
    pdf.cell(0, 10, "Relatório de Telemóveis", ln=True, align='C')
    pdf.set_font("Arial", size=7)

    # Usa a largura da página e reparte colunas maiores para os campos textuais.
    pesos = [10, 14, 18, 22, 25, 15, 15, 17, 12, 30]
    largura_util = pdf.w - pdf.l_margin - pdf.r_margin
    total_pesos = sum(pesos[:len(df.columns)])
    larguras = [largura_util * peso / total_pesos for peso in pesos[:len(df.columns)]]

    def dividir_texto(valor, largura):
        palavras = str(valor).split()
        linhas = []
        atual = ""
        for palavra in palavras or [""]:
            tentativa = f"{atual} {palavra}".strip()
            if pdf.get_string_width(tentativa) <= largura - 2:
                atual = tentativa
                continue
            if atual:
                linhas.append(atual)
            atual = ""
            for caractere in palavra:
                if pdf.get_string_width(atual + caractere) > largura - 2:
                    linhas.append(atual)
                    atual = caractere
                else:
                    atual += caractere
        if atual or not linhas:
            linhas.append(atual)
        return linhas

    def desenhar_linha(valores, cabecalho=False):
        textos = [dividir_texto(valor, larguras[i]) for i, valor in enumerate(valores)]
        altura = max(len(texto) for texto in textos) * 4 + 2
        if pdf.get_y() + altura > pdf.h - pdf.b_margin:
            pdf.add_page()
            if not cabecalho:
                desenhar_linha(df.columns, cabecalho=True)
        x, y = pdf.l_margin, pdf.get_y()
        for i, linhas in enumerate(textos):
            pdf.rect(x, y, larguras[i], altura)
            for numero, texto in enumerate(linhas):
                pdf.set_xy(x + 1, y + 1 + numero * 4)
                pdf.cell(larguras[i] - 2, 4, texto)
            x += larguras[i]
        pdf.set_xy(pdf.l_margin, y + altura)

    desenhar_linha(df.columns, cabecalho=True)
    pdf.set_font("Arial", size=7)
    for _, row in df.iterrows():
        desenhar_linha([str(valor) for valor in row])

    pdf.ln(3)
    pdf.set_font("Arial", size=10)
    pdf.cell(0, 10, f"Número de Telemóveis: {len(df)}", ln=True)
    pdf.output("telemoveis.pdf")
    print("Dados exportados para telemoveis.csv e telemoveis.pdf.")
