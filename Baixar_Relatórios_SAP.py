import pyautogui
import time
import threading
import subprocess
import os
import pygetwindow as gw
import win32com.client as win32
import tkinter as tk
from tkinter import messagebox

sap_logon_shortcut = r"C:\ProgramData\Microsoft\Windows\Start Menu\Programs\SAP Front End\SAP Logon.lnk"

if os.path.exists(sap_logon_shortcut):
    subprocess.Popen(['start', '', sap_logon_shortcut], shell=True)
    print("Abrindo SAP Logon...")

    # Espera até a janela do SAP Logon aparecer
while True:
        windows = gw.getWindowsWithTitle('SAP Logon')
        if windows:
            print("SAP Logon detectado.")
            break
        time.sleep(0.5)

time.sleep(1)  # Pequeno delay extra para garantir que a janela esteja pronta
for _ in range (2):
        pyautogui.click(x=300, y=100)
else:
    print("Atalho do SAP Logon não encontrado.")

time.sleep(8)

pyautogui.write('SUA_MATRICULA')
pyautogui.press('tab')
pyautogui.write('SUA_SENHA')
pyautogui.press('enter')

pyautogui.click(button='left')

def cronometro():
    start_time = time.time()
    while True:
        elapsed_time = time.time() - start_time
        print(f"\rAguardando abrir relatório... ({int(elapsed_time)} segundos)", end="")
        time.sleep(1)

def cronometro1():
    start_time = time.time()
    while True:
        elapsed_time = time.time() - start_time
        print(f"\rAguardando abrir relatório... ({int(elapsed_time)} segundos)", end="")


        time.sleep(1)

#Clicar na barra de comandos e esperar o início
time.sleep(1)
pyautogui.moveTo(100,50)
pyautogui.click(button='left')
print("Aguardando início...\n")

#Entra na transação
pyautogui.write('ZBRMM0234')
pyautogui.press('enter')
time.sleep(1)
print("Preenchendo dados da transação ZBRMM0234\n")

#Preenche os campos na transação e gera o relatório
pyautogui.write('5100')
for _ in range(4):
    pyautogui.press('down')
pyautogui.write('SUA_MATRICULA')
pyautogui.hotkey('F8')
time.sleep(1)
print("Exportando planilha eletrônica\n")

#Clicar no relatório e escolher a opção planilha eletrônica
pyautogui.moveTo(700, 499)
for _ in range(2):
    pyautogui.click(button='right')
pyautogui.moveTo(710, 655)
time.sleep(1)
pyautogui.click(button='left')
time.sleep(1)

#Dar OK na caixa de texto
pyautogui.press('enter')
pyautogui.press('enter')
time.sleep(1)
print("Escolhendo local para o arquivo exportado\n")

#Selecionar área de trabalho
pyautogui.moveTo(100, 450)
pyautogui.click(button='left')
time.sleep(1)
pyautogui.click(button='left')

#Selecionar OneDrive
pyautogui.moveTo(150, 350)
time.sleep(1)
pyautogui.click(button='left')
pyautogui.click(button='left')
time.sleep(1)

#Pesquisa a pasta de PowerBI no OneDrive
pyautogui.write('PO')
pyautogui.press('enter')
time.sleep(1)
print("Renomeando planilha e salvando no OneDrive\n")

#Salva o arquivo como nome "export"
for _ in range(2):
    pyautogui.hotkey('tab')
pyautogui.write('export')
for _ in range(2):
    pyautogui.hotkey('tab')
pyautogui.press('enter')
print("Permitindo a substituição de planilha existente\n")

#Substitui a planilha já existente no OneDrive
time.sleep(1)
pyautogui.press('left')
pyautogui.press('enter')
print("Permite o SAP substituir a planilha existente\n")

#Clica em permitir para salvar e substituir o arquivo
time.sleep(1)
pyautogui.press('left')
pyautogui.press('enter')
print("Recusando a abertura automática da planilha\n")

#Clica em Recusar para não abrir a planilha baixada
time.sleep(1)
pyautogui.press('enter')
time.sleep(1)
pyautogui.press('enter')
print("Planilha de aprovadores extraída\n")
print("Voltando para a página inicial\n")

#Voltar para a página inicial
for _ in range(2):
    pyautogui.hotkey('F3')

#Entra na transação
pyautogui.moveTo(100,50)
pyautogui.click(button='left')
pyautogui.write('ZBRMM0234')
pyautogui.press('enter')
time.sleep(1)
print("Preenchendo dados da transação ZBRMM0234\n")

#Preenche os campos na transação e gera o relatório
pyautogui.write('5000')
for _ in range(4):
    pyautogui.press('down')
pyautogui.write('SUA_MATRICULA')
pyautogui.hotkey('F8')
time.sleep(1)
print("Exportando planilha eletrônica\n")

#Clicar no relatório e escolher a opção planilha eletrônica
pyautogui.moveTo(700, 499)
for _ in range(2):
    pyautogui.click(button='right')
pyautogui.moveTo(710, 655)
time.sleep(1)
pyautogui.click(button='left')
time.sleep(1)

#Dar OK na caixa de texto
pyautogui.press('enter')
pyautogui.press('enter')
time.sleep(1)
print("Escolhendo local para o arquivo exportado\n")

#Selecionar área de trabalho
pyautogui.moveTo(100, 450)
pyautogui.click(button='left')
time.sleep(1)
pyautogui.click(button='left')

#Selecionar OneDrive
pyautogui.moveTo(150, 350)
time.sleep(1)
pyautogui.click(button='left')
pyautogui.click(button='left')
time.sleep(1)

#Pesquisa a pasta de PowerBI no OneDrive
pyautogui.write('PO')
pyautogui.press('enter')
time.sleep(1)
print("Renomeando planilha e salvando no OneDrive\n")

#Salva o arquivo como nome "export"
for _ in range(2):
    pyautogui.hotkey('tab')
pyautogui.write('export 5000')
for _ in range(2):
    pyautogui.hotkey('tab')
pyautogui.press('enter')
print("Permitindo a substituição de planilha existente\n")

#Substitui a planilha já existente no OneDrive
time.sleep(1)
pyautogui.press('left')
pyautogui.press('enter')
print("Permite o SAP substituir a planilha existente\n")

#Clica em permitir para salvar e substituir o arquivo
time.sleep(1)
pyautogui.press('left')
pyautogui.press('enter')
print("Recusando a abertura automática da planilha\n")

#Clica em Recusar para não abrir a planilha baixada
time.sleep(1)
pyautogui.press('enter')
time.sleep(1)
pyautogui.press('enter')
print("Planilha de aprovadores extraída\n")
print("Voltando para a página inicial\n")

#Voltar para a página inicial
for _ in range(2):
    pyautogui.hotkey('F3')
    time.sleep(0.5)

#Digitar a nova transação
pyautogui.moveTo(100,50)
pyautogui.click(button='left')
pyautogui.write('ME5A')
pyautogui.press('enter')
time.sleep(1)
print("Preenchendo dados da transação ME5A\n")

#Preencher as informações da transação e gera o relatório
for _ in range(5):
    pyautogui.press('down')
pyautogui.write('ALV')
pyautogui.press('down')
pyautogui.hotkey('shift','F4')
time.sleep(1)
pyautogui.moveTo(20,175)
pyautogui.click(button='left')
pyautogui.moveTo(40,175)
pyautogui.click(button='left')
for _ in range(13):
    pyautogui.press('down')
    time.sleep(0.1)
pyautogui.moveTo(60,320)
for _ in range(2):
    pyautogui.click(button='left')
time.sleep(3)
pyautogui.moveTo(600,200)
pyautogui.click(button='left')
pyautogui.write('SUA_MATRICULA')
pyautogui.press('enter')
time.sleep(1)
pyautogui.hotkey('F8')
thread = threading.Thread(target=cronometro)
thread.daemon = True
thread.start()
time.sleep(60)
print("\nSelecionando Layout de relatório\n")

#Selecionar o Layout de colunas
pyautogui.hotkey('ctrl','F9')
time.sleep(0.1)
pyautogui.press('right')
time.sleep(0.1)
pyautogui.write('e')
time.sleep(0.1)
pyautogui.press('enter')
time.sleep(0.1)
pyautogui.hotkey('tab')
time.sleep(0.1)
pyautogui.press('enter')
time.sleep(1)
print("\nExportando planilha eletrônica\n")

#Clicar no relatório e escolher a opção planilha eletrônica
pyautogui.moveTo(700, 500)
for _ in range(2):
    pyautogui.click(button='right')
time.sleep(0.1)
pyautogui.moveTo(710, 635)
pyautogui.click(button='left')
time.sleep(0.1)

#Dar OK na caixa de texto
pyautogui.press('enter')
thread = threading.Thread(target=cronometro1)
thread.daemon = True
thread.start()
time.sleep(5)
print("\nEscolhendo local para o arquivo exportado\n")

#Selecionar área de trabalho
pyautogui.moveTo(100, 450)
pyautogui.click(button='left')
time.sleep(0.5)
pyautogui.click(button='left')

#Selecionar OneDrive
pyautogui.moveTo(150, 350)
time.sleep(0.5)
for _ in range (2):
    pyautogui.click(button='left')
time.sleep(0.5)

#Pesquisa a pasta de PowerBI no OneDrive
pyautogui.write('PO')
pyautogui.press('enter')
time.sleep(0.5)
print("\nRenomeando planilha e salvando no OneDrive\n")

#Salva o arquivo como nome "REQUISICOES"
for _ in range(2):
    pyautogui.hotkey('tab')
time.sleep(0.5)
pyautogui.write('REQUISICOES')
time.sleep(0.5)
for _ in range(2):
    pyautogui.hotkey('tab')
pyautogui.press('enter')
print("\nPermitindo a substituição de planilha existente\n")

#Substitui a planilha já existente no OneDrive
time.sleep(0.5)
pyautogui.press('left')
pyautogui.press('enter')
time.sleep(2)
print("\nPermite o SAP substituir a planilha existente\n")

#Clica em permitir para salvar e substituir o arquivo
time.sleep(0.5)
pyautogui.press('left')
pyautogui.press('enter')
time.sleep(2)
print("\nRecusando a abertura automática da planilha\n")

#Clica em Recusar para não abrir a planilha baixada
time.sleep(0.5)
pyautogui.press('enter')
time.sleep(0.5)
pyautogui.press('enter')
print("\nRelatórios extraídos e salvos no One Drive!\n")

# Caminho da pasta onde estão os arquivos
folder_path = r"C:\Users\guilherme.theo\OneDrive - JSL SA\Power BI"

# Nomes dos arquivos
files = ["export.xlsx", "export 5000.xlsx"]

# Inicia o Excel
excel = win32.gencache.EnsureDispatch('Excel.Application')
excel.Visible = True  # Torna o Excel visível

# Abre os arquivos
workbooks = {}
for file in files:
    file_path = os.path.join(folder_path, file)
    workbook = excel.Workbooks.Open(file_path)
    workbooks[file] = workbook
    print(f"Abrindo {file}...")

# Aguarda um pouco para garantir que os arquivos estejam carregados
time.sleep(2)

# Ativa a planilha "export 5000.xlsx"
target_wb = workbooks["export 5000.xlsx"]
target_wb.Activate()

# Seleciona a primeira aba da planilha
sheet = target_wb.Sheets(1)
sheet.Activate()

# Seleciona e copia todo o conteúdo a partir da linha 2 (ignorando o cabeçalho)
used_range = sheet.UsedRange
start_row = used_range.Row + 1  # pula o cabeçalho
start_col = used_range.Column
end_row = used_range.Row + used_range.Rows.Count - 1
end_col = used_range.Column + used_range.Columns.Count - 1

# Define o intervalo a ser copiado
range_to_copy = sheet.Range(
    sheet.Cells(start_row, start_col),
    sheet.Cells(end_row, end_col)
)
range_to_copy.Select()
range_to_copy.Copy()

print("Conteúdo (exceto o cabeçalho) copiado da planilha 'export 5000.xlsx'.")


# Ativa a planilha "export.xlsx"
target_wb = workbooks["export.xlsx"]
target_sheet = target_wb.Sheets(1)
target_sheet.Activate()

# Encontra a primeira linha vazia
last_row = target_sheet.Cells(target_sheet.Rows.Count, 1).End(-4162).Row # -4162 = xlUp
next_row = last_row + 1

# Cola os dados a partir da primeira linha vazia
target_sheet.Cells(next_row, 1).Select()
target_sheet.Paste()

print(f"Conteúdo colado na planilha 'export.xlsx' a partir da linha {next_row}.")


# Salva e fecha apenas os dois arquivos abertos pelo script
for file, wb in workbooks.items():
    wb.Save()
    wb.Close(SaveChanges=0) # 0 = não perguntar para salvar novamente
    print(f"Arquivo '{file}' salvo e fechado.")

print("Processo concluído.")

# Cria uma janela oculta
root = tk.Tk()
root.withdraw()

# Exibe a mensagem
messagebox.showinfo("Concluído", "O relatório foi baixado, renomeado e movido com sucesso!")
