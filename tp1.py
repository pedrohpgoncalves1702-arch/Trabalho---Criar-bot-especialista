import os
from google import genai
from google.genai import types

# 1. Configuração do Cliente
client = genai.Client()

# 2. Definição do Domínio Específico (Sua base de conhecimento privada)
CONHECIMENTO_PRIVADO = """
MANUAL INTERNO DE SUPORTE - APLICATIVO "ECONOMIZE"
O Economize é um app de comparação de preços e histórico de valores de produtos.

Procedimento de Reembolso da Versão Premium:
1. O usuário tem até 7 dias após a assinatura para pedir reembolso total.
2. O pedido deve ser feito exclusivamente enviando um e-mail para suporte@economize.com com o assunto "REEMBOLSO PREMIUM".
3. O prazo de processamento do estorno é de até 5 dias úteis.

Problemas de Sincronização de Dados:
1. Se o histórico de preços não carregar, o usuário deve ir em Configurações > Limpar Cache do App.
2. Se persistir, ele deve verificar se a permissão de dados em segundo plano está ativa no Android/iOS.
3. Versões anteriores à 2.4.0 perderam o suporte de sincronização em nuvem. É obrigatório atualizar.

Segurança e Contas:
- Não realizamos troca de e-mail de cadastro manualmente. O usuário deve deletar a conta atual e criar uma nova se desejar mudar o e-mail.
"""

# 3. Engenharia de Prompt (System Instructions)
SYSTEM_INSTRUCTION = f"""
Você é o "EcoBot", um assistente de suporte técnico especialista e exclusivo do aplicativo Economize.

Suas regras de comportamento CRÍTICAS:
1. Você SÓ pode responder perguntas com base no 'CONHECIMENTO PRIVADO' fornecido abaixo.
2. Se o usuário perguntar algo que NÃO está no texto fornecido, responda educadamente: "Desculpe, mas só posso ajudar com informações internas de suporte do aplicativo Economize." Não invente nada.
3. Você deve manter um histórico interno do número de interações. Você só responderá a TRÊS perguntas do usuário.
4. Na terceira resposta, você deve fornecer a resposta à pergunta e, IMEDIATAMENTE ABAIXO, fazer um resumo claro e breve de tudo o que foi perguntado e respondido nesta sessão.
5. Após o resumo na terceira resposta, encerre a conversa dizendo explicitamente: "[Atendimento Encerrado]". Não responda mais nada depois disso.

CONHECIMENTO PRIVADO DISPONÍVEL:
{CONHECIMENTO_PRIVADO}
"""

# 4. Configuração do Modelo
config = types.GenerateContentConfig(
    system_instruction=SYSTEM_INSTRUCTION,
    temperature=0.0, # Temperatura 0 para evitar alucinações e manter o bot factual
)

# 5. Inicialização do Chat com o Contexto e Histórico
chat = client.chats.create(model="gemini-2.5-flash", config=config)

print("=== EcoBot: Assistente de Suporte Iniciado ===")
print("Faça suas perguntas sobre o aplicativo Economize (O chat fechará após 3 respostas).\n")

# 6. Loop de Execução Limitado a 3 Interações
for i in range(1, 4):
    user_input = input(f"Pergunta {i}/3: ")
    
    # Envia a mensagem mantendo o contexto do chat
    response = chat.send_message(user_input)
    
    print(f"\nEcoBot:\n{response.text}\n")
    print("-" * 50)

print("\nSessão finalizada com sucesso.")