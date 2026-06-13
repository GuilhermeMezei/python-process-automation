import os
import re

# Caminho da pasta (ajuste se necessário)
pasta = r"C:\Users\guilherme.theo\Downloads\Docs Movida"

# Expressão regular:
# Procura por 'CRLVDigital_' seguido de exatamente 7 caracteres (placa)
padrao = re.compile(r"CRLVDigital_([A-Z0-9]{7})", re.IGNORECASE)

for nome_arquivo in os.listdir(pasta):
    caminho_antigo = os.path.join(pasta, nome_arquivo)

    # Trabalha apenas com arquivos (ignorando pastas)
    if os.path.isfile(caminho_antigo) and nome_arquivo.lower().endswith(".pdf"):
        match = padrao.search(nome_arquivo)

        if match:
            placa = match.group(1).upper()
            novo_nome = f"{placa}.pdf"
            caminho_novo = os.path.join(pasta, novo_nome)

            # Evita sobrescrever caso já exista arquivo com o mesmo nome
            if not os.path.exists(caminho_novo):
                os.rename(caminho_antigo, caminho_novo)
                print(f"Renomeado: {nome_arquivo} -> {novo_nome}")
            else:
                print(f"⚠️ Já existe: {novo_nome} (ignorado)")
        else:
            print(f"❌ Padrão não encontrado em: {nome_arquivo}")