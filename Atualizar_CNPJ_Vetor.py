import pandas as pd
import pyautogui
import time

# Lê a planilha
caminho_arquivo = r"C:\Users\guilherme.theo\OneDrive - JSL SA\Área de Trabalho\CNPJ.xlsx"
df = pd.read_excel(caminho_arquivo)

# Aguarda 5 segundos antes de começar
print("Automação começando em 5 segundos...")
time.sleep(5)

# Loop por todas as linhas da planilha
for index, row in df.iterrows():
    placa = row['Placa']
    cnpj = str(row['CNPJ'])  # Garante que o CNPJ seja string
    print(f"Processando linha {index + 1}: Placa={placa}, CNPJ={cnpj}")

    # Clica no campo "Placa" e digita
    pyautogui.click(x=46, y=280)
    time.sleep(1)
    pyautogui.write(placa)
    pyautogui.press('tab')  # Pressiona TAB para carregar os dados da placa
    time.sleep(3)  # Aguarda o sistema carregar

    # Clica no campo "CNPJ PROPRIETÁRIO" e digita
    pyautogui.click(x=383, y=398)
    time.sleep(1)
    pyautogui.write(cnpj)
    time.sleep(1.5)

    # Clica no botão "Salvar"
    pyautogui.click(x=1295, y=695)
    time.sleep(6)  # Aguarda o sistema salvar

    # Clica no botão "Novo"
    pyautogui.click(x=41, y=698)
    time.sleep(2)  # Aguarda o sistema liberar novo cadastro

print("Automação finalizada com sucesso!")

