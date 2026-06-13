import fitz  # PyMuPDF
import os

# Solicita ao usuário as placas
print("Digite as placas, uma por linha. Quando terminar, pressione Enter duas vezes:")
placas_input = []
while True:
    linha = input()
    if linha == "":
        break
    placas_input.append(linha.strip())

# Define o caminho da pasta PDF na área de trabalho
pasta_pdf = r"C:\Users\guilherme.theo\OneDrive - JSL SA\Área de Trabalho\PDF"
os.makedirs(pasta_pdf, exist_ok=True)

# Gera os PDFs
for placa in placas_input:
    doc = fitz.open()
    doc.new_page()
    caminho_arquivo = os.path.join(pasta_pdf, f"{placa}.pdf")
    doc.save(caminho_arquivo)
    doc.close()

print(f"{len(placas_input)} arquivos PDF foram gerados na pasta: {pasta_pdf}")
