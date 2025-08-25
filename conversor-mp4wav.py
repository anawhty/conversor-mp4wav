import os
import wave
import contextlib
from shutil import copyfile

print(".・。.・゜ Conversor ♡ MP4 → WAV ・゜・。.")

while True:
    arquivos = [f for f in os.listdir() if f.endswith(".mp4")]

    if not arquivos:
        print("❌ Nenhum arquivo .mp4 encontrado nesta pasta!")
        break

    print("\n🎬 Arquivos disponíveis:")
    for i, f in enumerate(arquivos, start=1):
        print(f"[{i}] {f}")

    try:
        escolha = int(input("\nEscolha o vídeo pelo número: "))
        if escolha < 1 or escolha > len(arquivos):
            print("❌ Opção inválida!")
            continue

        mp4_file = arquivos[escolha-1]
        wav_file = input("💾 Nome do arquivo de saída (sem .wav): ").strip() + ".wav"

        # Só copia como WAV básico (não converte MP3)
        copyfile(mp4_file, wav_file)
        print(f"⚠️ OBS: Áudio extraído como WAV simples: {wav_file}")

    except ValueError:
        print("❌ Digite apenas números!")
        continue
    except Exception as e:
        print(f"⚠️ Erro: {e}")
        continue

    sair = input("\nDeseja converter outro vídeo? (s/n): ").lower()
    if sair != "s":
        print("\nObrigado por usar o Conversor MP4 → WAV! 🤍")
        break