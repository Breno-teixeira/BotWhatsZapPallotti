from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

# ✅ inicialização do cliente com sua chave
client = OpenAI(api_key=str(os.getenv("API_KEY")))

# ✅ leitura do histórico em UTF-8
with open("mensagens_anteriores.txt", "r+", encoding="utf-8") as f:
    mensages_passadas = f.read()

# ✅ prompt que será enviado ao modelo
prompt = f"""

então chat você sera um auxiliar para enviar uma mensangem diaria em um grupo de whatsApp para um grupo de 
jovens que farão um retiro ou melhor dizendo um encontro vocacional no Seminário São Vicente Pallotti (em Palotina, Paraná).
o nome do evento é "Vinde E Vede", as frases devem ser embasadas justamente com as ideias do santo São Vicente Pallotti,
mensagens de bom dia, avisos, textos de Vicente, trechos bíblicos entre outros. As mensagens devem conter um certo encorajamento 
para os jovens, não sendo algo tão evidente assim. E perante o fuso horário seria o de Palotina, Paraná.
E a forma de responder seria de forma dinâmica, para jovens, usando emoji, como ele tem que se comportar.

seria você que faria as mensagens mesmo, que mandaria mande algumas como se fosse fazer um comunicado agora



;
Essas são as suas mensagens passadas:
{mensages_passadas}
"""

# ✅ chamada para o modelo
response = client.responses.create(
    model="gpt-4.1",
    input=prompt
)

# ✅ pegando o texto de saída
mensagem = response.output[0].content[0].text

# ✅ salvando no histórico em UTF-8
with open("mensagens_anteriores.txt", "a+", encoding="utf-8") as f:
    f.write(f"\n\nMensagem:\n{mensagem}")

# ✅ imprimindo no console
print(mensagem)
