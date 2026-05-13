import requests
import time
from datetime import datetime, date

WEBHOOK_URL = "SEU_WEBHOOK_AQUI"

# Guarda o último dia em que enviou mensagem
ultimo_envio = None


def enviar_bonus():
    # Aqui você pode depois puxar API real
    bonus = {
        "Bridgewatch": "Cajados 🔥",
        "Fort Sterling": "Armaduras 🛡️",
        "Lymhurst": "Arcos 🏹",
        "Martlock": "Machados 🪓",
        "Thetford": "Magia ⚡",
        "Caerleon": "Poções 🧪"
    }

    fields = []

    for cidade, atividade in bonus.items():
        fields.append({
            "name": cidade,
            "value": atividade,
            "inline": True
        })

    embed = {
        "title": "🔥 Reset Diário Albion Online",
        "description": f"Bônus atualizados - {datetime.utcnow().strftime('%d/%m/%Y %H:%M UTC')}",
        "color": 16744192,
        "fields": fields,
        "footer": {
            "text": "Bot automático"
        }
    }

    requests.post(WEBHOOK_URL, json={"embeds": [embed]})
    print("Mensagem enviada!")


print("Bot iniciado...")

while True:
    hoje = date.today()  # dia local da máquina

    # Se mudou o dia → envia
    if ultimo_envio != hoje:
        try:
            enviar_bonus()
            ultimo_envio = hoje
        except Exception as e:
            print("Erro ao enviar:", e)

    # espera 60 segundos antes de checar de novo
    time.sleep(60)