# Monitor de Temperatura com Alerta – NodeMCU ESP32

Atividade prática da disciplina **Programação para Sistemas Embarcados** (Prof. Dr. Thiago Ferauche).

## Integrantes

- Arthur Iwankiu Castro (RA 2822116)
- Enzo da Silva Passos (RA 7047045)
- Francklin Roberto dos Santos Junior (RA 9125435)
- Kayque de Jesus Levy Rodrigues (RA 6593272)
- Miguel Nepomuceno Gil (RA 5196718)
- Vitor Oliveira Christovam (RA 2362780)

## Descrição

Aplicação em MicroPython para o NodeMCU ESP32, simulada no Wokwi. O ESP32 lê a temperatura de um sensor DHT22 a cada 2 segundos e a compara com um limite informado pelo usuário no monitor serial. Quando a temperatura atinge ou ultrapassa o limite, um LED vermelho acende e um alerta é enviado por Wi-Fi para um bot do Telegram.

- **Sensor:** DHT22 no GPIO 15
- **Atuador:** LED vermelho com resistor de 1 kΩ no GPIO 2
- **Comunicação:** Wi-Fi (rede `Wokwi-GUEST`) com requisição HTTPS para a API do Telegram (`sendMessage`), além do monitor serial

## Funcionamento

1. Ao iniciar, o programa pede o limite de temperatura no monitor serial.
2. Conecta-se ao Wi-Fi e passa a medir a temperatura a cada 2 segundos.
3. Temperatura maior ou igual ao limite: o LED acende e um único alerta é enviado ao Telegram (não se repete enquanto a temperatura continuar alta).
4. Temperatura abaixo do limite: o LED apaga e o alerta é rearmado.

## Arquivos

| Arquivo | Conteúdo |
| --- | --- |
| `main.py` | Código-fonte em MicroPython |
| `diagram.json` | Circuito do Wokwi (ESP32, DHT22, LED e resistor) |
| `wokwi-project.txt` | Link do projeto original no Wokwi |

## Como executar

1. Abra a simulação: https://wokwi.com/projects/480787339754747905
2. Em `main.py`, substitua `SEU_TOKEN_DO_BOT` pelo token do seu bot (criado no @BotFather) e `SEU_CHAT_ID` pelo ID do seu chat.
3. Envie `/start` para o bot no Telegram, para que ele possa mandar mensagens para você.
4. Inicie a simulação, digite o limite de temperatura no monitor serial e pressione Enter.
5. Clique no DHT22 para alterar a temperatura e observar o LED e os alertas.

> O token do bot é uma credencial: não o publique no repositório.
