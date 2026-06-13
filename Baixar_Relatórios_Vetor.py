import pyautogui as pag
import time
import pyperclip    
import time
from pathlib import Path

URL_SISTEMA_1 = "https://gtf.csbrasilfrotas.com.br/login.php"
URL_SISTEMA_2 = "https://gtf.csbrasilservicos.com.br/login.php"
URL_OUTLOOK   = "https://outlook.office.com/mail/"

def abrir_tres_guias_no_chrome():
    # Segurança e estabilidade
    pag.FAILSAFE = True
    pag.PAUSE = 0.3

    # 1) Abre o Executar (Win + R)
    pag.hotkey("win", "r")
    time.sleep(0.6)

    # 2) Abre o Google Chrome
    pag.typewrite("chrome.exe\n")
    time.sleep(2.5)  # tempo para o Chrome abrir completamente

    # ===== ABA 1 – Sistema Frotas =====
    pag.hotkey("ctrl", "l")  # foca a barra de endereços
    pag.typewrite(URL_SISTEMA_1)
    pag.press("enter")
    time.sleep(5)

    # ===== ABA 2 – Sistema Serviços =====
    pag.hotkey("ctrl", "t")  # nova aba
    time.sleep(0.5)
    pag.hotkey("ctrl", "l")
    pag.typewrite(URL_SISTEMA_2)
    pag.press("enter")
    time.sleep(5)

    # ===== ABA 3 – Outlook Web =====
    pag.hotkey("ctrl", "t")  # nova aba
    time.sleep(0.5)
    pag.hotkey("ctrl", "l")
    pag.typewrite(URL_OUTLOOK)
    pag.press("enter")
    time.sleep(5)

if __name__ == "__main__":
    abrir_tres_guias_no_chrome()

#Volta para o Vetor Frotas e confirma o login
pag.hotkey("ctrl","1")
time.sleep(1)
pag.press('enter')

#Entra no Outlook e abre o e-mail mais recente
pag.hotkey("ctrl","3")
time.sleep(15)
pag.click(396, 279)
time.sleep(4)

#Copia o código enviado no outlook
for _ in range (2):
    pag.click(796, 459)
pag.hotkey("ctrl","c")

#Cola o Código no Vetor e entra
pag.hotkey("ctrl","1")
pag.hotkey("ctrl","v")
pag.press('tab')
time.sleep(0.5)
pag.press('enter')
time.sleep(1)

#Volta para o Vetor Transportes e confirma o login
pag.hotkey("ctrl","2")
time.sleep(1)
pag.press('enter')

#Entra no Outlook e abre o e-mail mais recente
pag.hotkey("ctrl","3")
time.sleep(15)
pag.click(396, 279)
time.sleep(4)

#Copia o código enviado no outlook
for _ in range (2):
    pag.click(802, 503)
pag.hotkey("ctrl","c")

#Cola o Código no Vetor e entra
pag.hotkey("ctrl","2")
pag.hotkey("ctrl","v")
pag.press('tab')
time.sleep(0.5)
pag.press('enter')
time.sleep(1)

#Baixar Relação de Frotas no Frotas
pag.hotkey("ctrl","1")
pag.click(1086, 157) #coordenada Menu Vetor Frotas
pyperclip.copy("Relação de Frotas")
pag.hotkey('ctrl','v')
pag.press('backspace')
pag.write('s')
time.sleep(3)
pag.press('tab')
pag.press('enter')
time.sleep(7)
for _ in range (7):
    pag.press('tab')
for _ in range (4):
    pag.press('down')
for _ in range (15):
    pag.press('tab')
pag.press('space')
pag.press('tab')
pag.press('enter')

#Baixar Relação de Frotas no Transportes
pag.hotkey("ctrl","2")
pag.click(984, 116) #coordenada Menu Vetor Frotas
pyperclip.copy("Relação de Frotas")
pag.hotkey('ctrl','v')
pag.press('backspace')
pag.write('s')
time.sleep(3)
pag.press('tab')
pag.press('enter')
time.sleep(7)
for _ in range (7):
    pag.press('tab')
for _ in range (4):
    pag.press('down')
for _ in range (15):
    pag.press('tab')
pag.press('space')
pag.press('tab')
pag.press('enter')