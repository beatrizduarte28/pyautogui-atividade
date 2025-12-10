import pyautogui
import time

# Espera 3 segundos antes de começar (dá tempo de você abrir a janela certa)
time.sleep(3)

# Digita um texto
pyautogui.write("Olá! Esta é a atividade do PyAutoGUI.", interval=0.1)

# Pressiona Enter
pyautogui.press("enter")

# Abre o menu iniciar (Windows)
pyautogui.press("win")
time.sleep(1)

# Digita o nome de um programa
pyautogui.write("calculadora", interval=0.1)

# Pressiona Enter para abrir o programa
pyautogui.press("enter")