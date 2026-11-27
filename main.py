import network
import time
import dht
import machine
import urequests
from machine import Pin

TOKEN = "SEU_TOKEN_DO_BOT"
CHAT_ID = "SEU_CHAT_ID"

while True:
    try:
        LIMITE = float(input("Digite a temperatura limite: "))
        break
    except ValueError:
        print("Digite um número válido!")

print("Limite configurado:", LIMITE, "°C")

sensor = dht.DHT22(machine.Pin(15))

led = machine.Pin(2, machine.Pin.OUT)

led.value(0)

wifi = network.WLAN(network.STA_IF)
wifi.active(True)
wifi.connect("Wokwi-GUEST", "")

print("Conectando ao Wi-Fi...")

while not wifi.isconnected():
    time.sleep(1)

print("Wi-Fi conectado!")

alerta_enviado = False

url = "https://api.telegram.org/bot" + TOKEN + "/sendMessage"

while True:
    try:
        sensor.measure()
        temperatura = sensor.temperature()

        print("Temperatura:", temperatura, "°C")
        
        if temperatura >= LIMITE:
            led.value(1)
        else:
            led.value(0)

        if temperatura >= LIMITE and not alerta_enviado:

            texto = "ALERTA DE TEMPERATURA! Temperatura atual: " + str(temperatura) + " C"

            dados = "chat_id=" + str(CHAT_ID) + "&text=" + texto

            cabecalho = {
                "Content-Type": "application/x-www-form-urlencoded"
            }

            resposta = urequests.post(url, data=dados, headers=cabecalho)

            print("Resposta do Telegram:", resposta.text)

            print("Notificação enviada!")

            alerta_enviado = True

        elif temperatura < LIMITE:
            alerta_enviado = False

    except Exception as erro:
        print("Erro:", erro)

    time.sleep(2)