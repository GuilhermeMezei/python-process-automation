import os
import PyPDF2
import pandas as pd
from openpyxl import load_workbook

# Caminho da pasta onde estão os PDFs
caminho_pasta = r"C:\Users\guilherme.theo\OneDrive - JSL SA\Área de Trabalho\CRLVs"
 
# Caminho do arquivo Excel onde o texto será colado
caminho_excel = r"C:\Users\guilherme.theo\OneDrive - JSL SA\Área de Trabalho\Python\Triagem.xlsx"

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
    dados.append({'Arquivo': nome_arquivo, 'Texto': texto_extraido, 'Placa':"", 'Cor': "", 'Empresa': "", 'Observação': "",'Carroceria':""})
 
# Criar um DataFrame com os dados extraídos
df = pd.DataFrame(dados)
 
# Salvar os dados no arquivo Excel
df.to_excel(caminho_excel, index=False)
 
# Carregar o arquivo Excel criado
wb = load_workbook(caminho_excel)
ws = wb.active
 
# Adicionar as fórmulas entre aspas nas células específicas
ws['C2'] = '"=ESQUERDA(A2;7)'
ws['D2'] = '"=SE(ÉNÚM(PROCURAR("BRANCA";B2));"BRANCA"; SE(ÉNÚM(PROCURAR("PRETA";B2));"PRETA"; SE(ÉNÚM(PROCURAR("PRATA";B2));"PRATA";SE(ÉNÚM(PROCURAR("VERMELHA";B2));"VERMELHA";SE(ÉNÚM(PROCURAR("AZUL";B2));"AZUL";SE(ÉNÚM(PROCURAR("VERDE";B2));"VERDE";SE(ÉNÚM(PROCURAR("AMARELA";B2));"AMARELA";SE(ÉNÚM(PROCURAR("CINZA";B2));"CINZA";SE(ÉNÚM(PROCURAR("FANTASIA";B2));"FANTASIA";"COR NÃO ENCONTRADA")))))))))'
ws['E2'] = '"=SE(ÉNÚM(PROCURAR("CS BRASIL";SUBSTITUIR(SUBSTITUIR(B2;CARACT(10);" ");CARACT(13);" "))); "CS BRASIL"; "CRLV em nome de Terceiro")'
ws['F2'] = '"=SE(ÉNÚM(PROCURAR("/2025";B2));ESQUERDA(EXT.TEXTO(B2;PROCURAR("/2025";B2)+5;100);PROCURAR("*";EXT.TEXTO(B2;PROCURAR("/2025";B2)+5;100))-1);SE(ÉNÚM(PROCURAR("/2024";B2));ESQUERDA(EXT.TEXTO(B2;PROCURAR("/2024";B2)+5;100);PROCURAR("*";EXT.TEXTO(B2;PROCURAR("/2024";B2)+5;100))-1);SE(ÉNÚM(PROCURAR("/2023";B2));ESQUERDA(EXT.TEXTO(B2;PROCURAR("/2023";B2)+5;100);PROCURAR("*";EXT.TEXTO(B2;PROCURAR("/2023";B2)+5;100))-1);SE(ÉNÚM(PROCURAR("/2022";B2));ESQUERDA(EXT.TEXTO(B2;PROCURAR("/2022";B2)+5;100);PROCURAR("*";EXT.TEXTO(B2;PROCURAR("/2022";B2)+5;100))-1);SE(ÉNÚM(PROCURAR("/2021";B2));ESQUERDA(EXT.TEXTO(B2;PROCURAR("/2021";B2)+5;100);PROCURAR("*";EXT.TEXTO(B2;PROCURAR("/2021";B2)+5;100))-1);SE(ÉNÚM(PROCURAR("/2020";B2));ESQUERDA(EXT.TEXTO(B2;PROCURAR("/2020";B2)+5;100);PROCURAR("*";EXT.TEXTO(B2;PROCURAR("/2020";B2)+5;100))-1);SE(ÉNÚM(PROCURAR("/2019";B2));ESQUERDA(EXT.TEXTO(B2;PROCURAR("/2019";B2)+5;100);PROCURAR("*";EXT.TEXTO(B2;PROCURAR("/2019";B2)+5;100))-1);SE(ÉNÚM(PROCURAR("/2018";B2));ESQUERDA(EXT.TEXTO(B2;PROCURAR("/2018";B2)+5;100);PROCURAR("*";EXT.TEXTO(B2;PROCURAR("/2018";B2)+5;100))-1);"Observação não encontrada"))))))))'
ws['G2'] = '"=SE(OU(MÍNIMO(SEERRO(PROCURAR("2P";B2);10^9);SEERRO(PROCURAR("4P";B2);10^9);SEERRO(PROCURAR("5P";B2);10^9))=10^9;SEERRO(PROCURAR("CS";B2;MÍNIMO(SEERRO(PROCURAR("2P";B2);10^9);SEERRO(PROCURAR("4P";B2);10^9);SEERRO(PROCURAR("5P";B2);10^9)));0)=0);"";ARRUMAR(EXT.TEXTO(B2;MÍNIMO(SEERRO(PROCURAR("2P";B2);10^9);SEERRO(PROCURAR("4P";B2);10^9);SEERRO(PROCURAR("5P";B2);10^9))+2;SEERRO(PROCURAR("CS";B2;MÍNIMO(SEERRO(PROCURAR("2P";B2);10^9);SEERRO(PROCURAR("4P";B2);10^9);SEERRO(PROCURAR("5P";B2);10^9)));0)-(MÍNIMO(SEERRO(PROCURAR("2P";B2);10^9);SEERRO(PROCURAR("4P";B2);10^9);SEERRO(PROCURAR("5P";B2);10^9))+2))))'

# Salvar o arquivo Excel com as fórmulas
wb.save(caminho_excel)
 
print("Texto extraído e salvo em uma planilha Excel!")