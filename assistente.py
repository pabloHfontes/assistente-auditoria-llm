import os
from google import genai

api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    print("ERRO: A variável de ambiente GEMINI_API_KEY não foi configurada.")
    exit()

client = genai.Client(api_key=api_key)

try:
    with open("prontuarios_ficticios.txt", "r", encoding="utf-8") as arquivo:
        texto_prontuarios = arquivo.read()
except FileNotFoundError:
    print("Erro: O arquivo prontuarios_ficticios.txt não foi encontrado.")
    exit()

print("=" * 50)
print("ASSISTENTE DE AUDITORIA CLÍNICA (LLM)")
print("=" * 50)
print("Digite sua pergunta sobre os prontuários ou 'sair' para encerrar.\n")

while True:
    pergunta_usuario = input("Sua pergunta: ")

    if pergunta_usuario.lower() in ['sair', 'exit', 'quit']:
        print("Encerrando o assistente. Até logo!")
        break

    if not pergunta_usuario.strip():
        continue

    prompt_completo = f"""
    Você é um assistente de auditoria clínica. Sua função é ler os prontuários abaixo e responder à pergunta do auditor de forma clara e objetiva.
    Baseie-se estritamente no texto fornecido. Se a informação não estiver no texto, diga que não foi encontrada.

    --- INÍCIO DOS PRONTUÁRIOS ---
    {texto_prontuarios}
    --- FIM DOS PRONTUÁRIOS ---

    Pergunta do Auditor: {pergunta_usuario}
    """

    print("\nConsultando a Inteligência Artificial...\n")
    
    try:
        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=prompt_completo,
        )
        print("=== RESPOSTA DA IA ===")
        print(response.text)
        print("\n" + "-" * 50 + "\n")
    
    except Exception as e:
        print(f"Ocorreu um erro ao consultar a IA: {e}\n")
