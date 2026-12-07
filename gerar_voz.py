import subprocess
import sys
from pathlib import Path

from conteudo import DURACOES, NARRACAO

SAIDA = Path(__file__).resolve().parent / "audio" / "narracao"
SAIDA.mkdir(parents=True, exist_ok=True)
motor = sys.argv[1] if len(sys.argv) > 1 else "edge"

for i, nome in enumerate(DURACOES, start=1):
    texto = NARRACAO.get(nome)
    if not texto:
        continue
    if motor == "edge":
        destino = SAIDA / f"{i:02d}.mp3"
        subprocess.run(["edge-tts", "--voice", "pt-BR-FranciscaNeural", "--rate=-5%",
                        "--text", texto, "--write-media", str(destino)], check=True)
    elif motor == "piper":
        destino = SAIDA / f"{i:02d}.wav"
        subprocess.run(["piper", "-m", "pt_BR-faber-medium", "-f", str(destino)],
                       input=texto.encode("utf-8"), check=True)
    else:
        sys.exit("Motor desconhecido: use 'edge' ou 'piper'.")
    print("gerado:", destino)
