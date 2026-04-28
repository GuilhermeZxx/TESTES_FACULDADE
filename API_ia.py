from google import genai

API_KEY = "AIzaSyB07cukjH3kh7zFnaCNsaxE0_GXQXXfv44"

if not API_KEY:
    raise ValueError("chave não encontrada no .env")


def resposta():
    try:
        client = genai.Client(api_key=API_KEY)
        print("iniciando chat, digite exit para sair")

        while True:
            pergunta = input("\nVoce: ")

            if pergunta.lower() in ["exit"]:
                print("encerrando chat")
                break

            response = client.models.generate_content(
                model='gemini-2.5-flash',
                contents=pergunta
            )

            print(f"gemini: {response.text}")

    except Exception as e:
        print(f"erro na conexão: {e}")

if __name__ == "__main__":
    resposta()