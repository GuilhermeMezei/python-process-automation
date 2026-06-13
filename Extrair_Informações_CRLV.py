import os
import PyPDF2
import pandas as pd
from openpyxl import load_workbook
 
# Caminho da pasta onde estão os PDFs
caminho_pasta = r"C:\Users\guilherme.theo\Downloads\CRLVs"
 
# Caminho do arquivo Excel onde o texto será colado
caminho_excel = r"C:\Users\guilherme.theo\Downloads\Python\CRLVs.xlsx"
 
# Lista para armazenar o texto de todos os PDFs
dados = []
 
# Percorrer todos os arquivos na pasta
for nome_arquivo in os.listdir(caminho_pasta):
    if nome_arquivo.endswith(".pdf"):
        caminho_pdf = os.path.join(caminho_pasta, nome_arquivo)
       
        # Abrir o arquivo PDF
        with open(caminho_pdf, 'rb') as pdf_file:
            leitor_pdf = PyPDF2.PdfReader(pdf_file)
           
            # Extrair texto de todas as páginas
            texto_extraido = ""
            for pagina in range(len(leitor_pdf.pages)):
                pagina_pdf = leitor_pdf.pages[pagina]
                texto_extraido += pagina_pdf.extract_text()
           
            # Adicionar o nome do arquivo e o texto extraído à lista de dados
            dados.append({'Arquivo': nome_arquivo, 'Texto': texto_extraido, 'Chassi': "", 'Placa': "", 'Renavam': ""})
 
# Criar um DataFrame com os dados extraídos
df = pd.DataFrame(dados)
 
# Salvar os dados no arquivo Excel
df.to_excel(caminho_excel, index=False)
 
# Carregar o arquivo Excel criado
wb = load_workbook(caminho_excel)
ws = wb.active
 
# Adicionar as fórmulas entre aspas nas células específicas
ws['C2'] = '"=EXT.TEXTO(B2;PROCURAR("/";B2;PROCURAR("/";B2;PROCURAR("/";B2;PROCURAR("/";B2;PROCURAR("/";B2;PROCURAR("/";B2;PROCURAR("/";B2;PROCURAR("/";B2;1)+1)+1)+1)+1)+1)+1)+1)+4;17)'
ws['D2'] = '"=EXT.TEXTO(B2;PROCURAR("agora.";B2;1)+18;7)'
ws['E2'] = '"=EXT.TEXTO(B2;PROCURAR("agora.";B2;1)+7;10)'
 
# Salvar o arquivo Excel com as fórmulas
wb.save(caminho_excel)
 
print("Texto extraído e salvo em uma planilha Excel!")