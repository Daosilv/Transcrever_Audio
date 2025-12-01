import whisper
import os

print("--- CONFIGURAÇÃO ---")
# 1. Configuração de Qualidade
print("Qualidades: tiny, base, small, medium, large")
qualidade = input("Digite a qualidade desejada (padrão 'small'): ").strip()
if not qualidade: qualidade = "small"

print(f"\n[1/3] Carregando modelo '{qualidade}'... (Isso usa memória RAM)")
try:
    model = whisper.load_model(qualidade)
except Exception as e:
    print(f"Erro ao baixar modelo. Verifique a internet.\nErro: {e}")
    exit()

# 2. Seleção de Arquivo
arquivo = input("\nDigite o nome do arquivo de áudio (ex: audio.mp3): ").strip()

if not os.path.exists(arquivo):
    print(f"ERRO: O arquivo '{arquivo}' não foi encontrado.")
else:
    print(f"\n[2/3] Iniciando transcrição de '{arquivo}'...")
    print("AVISO: O sistema mostrará o texto abaixo conforme for processado.")
    print("       Se parecer lento, é normal (processamento via CPU).")
    print("-" * 50)
    
    # --- AQUI ESTÁ A MUDANÇA MÁGICA ---
    # verbose=True: Mostra o tempo e o texto enquanto processa
    # fp16=False: Remove aquele aviso vermelho de erro de CPU
    result = model.transcribe(arquivo, verbose=True, fp16=False)
    
    print("-" * 50)
    print("\n[3/3] Processo finalizado!")

    # 3. Salvar
    nome_txt = f"{arquivo}_transcricao.txt"
    with open(nome_txt, "w", encoding="utf-8") as f:
        f.write(result["text"])
    
    print(f"Arquivo salvo com sucesso: {nome_txt}")
    input("\nPressione ENTER para sair...")
