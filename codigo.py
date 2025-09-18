import pyautogui
import time

# pyautogui.click -> clicar em algum lugar
# pyautogui.press -> apertar 1 tecla 
# pyautogui.write -> escrever um texto
# pyautogui.hotkey -> apertar um atalho
# string = texto -> str()

pyautogui.PAUSE = 0.5

# Passo 1: Entrar no sistema da empresa: https://dlp.hashtagtreinamentos.com/python/intensivao/login
# abrir o chrome
pyautogui.press("win")
time.sleep(1)
pyautogui.write("chrome", interval=0.5)
pyautogui.press("enter")
time.sleep(4)

# digitar o site
pyautogui.hotkey("ctrl", "l")
time.sleep(1)
pyautogui.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login", interval=0.05)
pyautogui.press("enter")
time.sleep(3)

# espera alguns segundos
time.sleep(10)

# maximizar a janela do navegador
pyautogui.hotkey("win", "up")
time.sleep(1)

# Passo 2: Fazer login
# clicar no e-mail
pyautogui.click(x=395, y=371)
pyautogui.write("blablabla@gmail.com", interval=0.05)

# clicar na senha
pyautogui.click(x=426, y=471)
pyautogui.write("senha123", interval=0.05)

# clicar em login
pyautogui.click(x=676, y=539)
time.sleep(3)

# Passo 3: Importar base de dados
import pandas

tabela = pandas.read_csv("produtos.csv")

print(tabela)

# Passo 4: Cadastrar 1 produto
for linha in tabela.index: 
    pyautogui.click(x=406, y=256)

    codigo = tabela.loc[linha, "codigo"]
    pyautogui.write(codigo)

    pyautogui.press("tab") # passar para o próximo campo
    marca = tabela.loc[linha, "marca"]
    pyautogui.write(marca)

    pyautogui.press("tab") # passar para o próximo campo
    tipo = tabela.loc[linha, "tipo"]
    pyautogui.write(tipo)

    pyautogui.press("tab") # passar para o próximo campo
    categoria = str(tabela.loc[linha, "categoria"]) # string = texto -> str()
    pyautogui.write(categoria)

    pyautogui.press("tab") # passar para o próximo campo
    preco_unitario = str(tabela.loc[linha, "preco_unitario"])
    pyautogui.write(preco_unitario)

    pyautogui.press("tab") # passar para o próximo campo
    custo = str(tabela.loc[linha, "custo"])
    pyautogui.write(custo)

    pyautogui.press("tab") # passar para o próximo campo
    obs = str(tabela.loc[linha, "obs"])

    if obs != "nan":
        pyautogui.write(obs)

    pyautogui.press("tab") # passar para o botão enviar
    pyautogui.press("enter")

    pyautogui.scroll(10000)

# Passo 5: Repetir para todos os produtos