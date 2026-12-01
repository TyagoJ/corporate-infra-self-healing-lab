import mysql.connector
import os
from datetime import datetime

config = {
    'user': 'monitor_bot',
    'password': 'SUA_SENHA_SEGURA_AQUI',
    'host': '127.0.0.1',
    'database': 'empresa_infra'
}

agora = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

try:
    conexao = mysql.connector.connect(**config)
    if conexao.is_connected():
        print(f"[{agora}] SUCESSO: O MySQL está respondendo perfeitamente!")
        conexao.close()
except Exception as erro:
    print(f"[{agora}] CRÍTICO: O MySQL caiu! Erro: {erro}")

    with open("/home/tiago/alerta.log", "a") as arquivo_log:
        arquivo_log.write(f"[{agora}] ALERTA: Banco caido. Tentando reiniciar...\n")

    os.system("sudo systemctl restart mysql")
