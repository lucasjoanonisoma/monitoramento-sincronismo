import psutil
import time
from datetime import datetime
import subprocess
from dotenv import load_dotenv

#PROCESSOS = {
    #"IntegracaoTrayNFe.exe": r"E:\FS\Programas\integrações\tray\nfe\IntegracaoTrayNFe.exe",
    #"IntegracaoTrayOrder.exe": r"E:\FS\Programas\integrações\tray\pedido\IntegracaoTrayOrder.exe",
    #"IntegracaoTrayProduct.exe": r"E:\FS\Programas\integrações\tray\produto\IntegracaoTrayProduct.exe"
#}

PROCESSOS = {
    "rustdesk.exe": r"C:\Program Files\RustDesk\rustdesk.exe"
}
INTERVALO = 600

def iniciar_processo(caminho_exe):

    try:
        subprocess.Popen(caminho_exe)
        return True

    except Exception as erro:
        escrever_log(f"ERRO ao iniciar processo: {erro}")
        return False
    
def escrever_log(texto):
    with open("monitor_integracoes.log", "a", encoding="utf-8") as arquivo:
        arquivo.write(texto + "\n")

def verificar_processo(nome_processo):
    for processo in psutil.process_iter(['name']):
        try:
            if processo.info['name'] == nome_processo:
                return True
        except (
            psutil.NoSuchProcess,
            psutil.AccessDenied,
            psutil.ZombieProcess
):
            pass

    return False

while True:
    data_hora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    for processo, caminho_exe in PROCESSOS.items():

        if verificar_processo(processo):
            mensagem = f"{data_hora} - OK - {processo} em execução"
            print(mensagem)
            escrever_log(mensagem)
        else:
            mensagem = f"{data_hora} - ERRO - {processo} parado"

            print(mensagem)
            escrever_log(mensagem)

            if iniciar_processo(caminho_exe):

                mensagem = f"{data_hora} - REINICIADO - {processo} iniciado com sucesso"
                print(mensagem)
                escrever_log(mensagem)
            else:

                mensagem = f"{data_hora} - FALHA - Não foi possível iniciar {processo}"
                print(mensagem)
                escrever_log(mensagem)

    time.sleep(INTERVALO)