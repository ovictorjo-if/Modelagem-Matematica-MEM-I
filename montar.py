import argparse
import subprocess
import sys
from pathlib import Path

from conteudo import DURACOES

RAIZ = Path(__file__).resolve().parent
VIDEOS = RAIZ / "media" / "videos" / "cenas" / "1080p30"
SAIDA = RAIZ / "saida"
AUDIO = RAIZ / "audio"
LIMITE = 240.0
ATRASO_NARRACAO = 0.5   # s: a voz entra depois do início de cada cena
VOLUME_TRILHA_COM_VOZ = 0.14
VOLUME_TRILHA_SOLO = 0.35


def run(cmd):
    print(">", " ".join(str(c) for c in cmd))
    subprocess.run([str(c) for c in cmd], check=True, cwd=RAIZ)


def duracao(arquivo):
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=nw=1:nk=1", str(arquivo)],
        capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def achar(pasta, nome):
    for ext in (".wav", ".mp3", ".m4a", ".ogg", ".flac"):
        p = pasta / f"{nome}{ext}"
        if p.exists():
            return p
    return None


def renderizar():
    run(["manim", "-r", "1920,1080", "--fps", "30", "-a", "cenas.py"])


def juntar_video():
    SAIDA.mkdir(exist_ok=True)
    linhas = []
    for nome in DURACOES:
        arq = VIDEOS / f"{nome}.mp4"
        if not arq.exists():
            sys.exit(f"Cena não renderizada: {arq}\nRode: python montar.py --renderizar")
        linhas.append(f"file '{arq}'")
    lista = SAIDA / "lista_cenas.txt"
    lista.write_text("\n".join(linhas) + "\n")
    mudo = SAIDA / "video_mudo.mp4"
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lista,
         "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p",
         "-an", mudo])
    return mudo


def montar_narracao():
    pasta = AUDIO / "narracao"
    arquivos = [achar(pasta, f"{i:02d}") for i in range(1, len(DURACOES) + 1)]
    if not any(arquivos):
        return None
    pecas = []
    for i, ((nome, dur), arq) in enumerate(zip(DURACOES.items(), arquivos), start=1):
        saida = SAIDA / f"narr_{i:02d}.wav"
        if arq is None:
            run(["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
                 "-t", dur, saida])
        else:
            d = duracao(arq)
            if ATRASO_NARRACAO + d > dur - 0.5:
                print(f"[AVISO] narração {i:02d} ({d:.1f} s) não cabe em {nome} ({dur:.0f} s). "
                      f"Reduza o texto, acelere a voz ou aumente a duração em conteudo.py.")
            ms = int(ATRASO_NARRACAO * 1000)
            run(["ffmpeg", "-y", "-i", arq,
                 "-af", f"adelay={ms}|{ms},apad=whole_dur={dur}",
                 "-ar", 44100, "-ac", 2, "-t", dur, saida])
        pecas.append(saida)
    lista = SAIDA / "lista_narracao.txt"
    lista.write_text("\n".join(f"file '{p}'" for p in pecas) + "\n")
    total = SAIDA / "narracao_total.wav"
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lista, "-c", "copy", total])
    return total


def mixar(mudo, narracao):
    final = SAIDA / "videoaula_final.mp4"
    total = duracao(mudo)
    trilha = achar(AUDIO, "trilha")
    entradas = ["-i", mudo]
    filtros, rotulos, idx = [], [], 1

    if trilha:
        entradas += ["-stream_loop", "-1", "-i", trilha]
        vol = VOLUME_TRILHA_COM_VOZ if narracao else VOLUME_TRILHA_SOLO
        filtros.append(
            f"[{idx}:a]atrim=0:{total:.3f},asetpts=N/SR/TB,"
            f"afade=t=in:st=0:d=3,afade=t=out:st={total - 4:.3f}:d=4,volume={vol}[m]")
        rotulos.append("[m]")
        idx += 1
    if narracao:
        entradas += ["-i", narracao]
        filtros.append(f"[{idx}:a]volume=1.0[n]")
        rotulos.append("[n]")
        idx += 1

    if not rotulos:
        run(["ffmpeg", "-y", "-i", mudo, "-c", "copy", final])
        return final

    if len(rotulos) > 1:
        filtros.append("".join(rotulos) + f"amix=inputs={len(rotulos)}:duration=longest:normalize=0[a]")
        saida_audio = "[a]"
    else:
        saida_audio = rotulos[0]

    run(["ffmpeg", "-y", *entradas, "-filter_complex", ";".join(filtros),
         "-map", "0:v", "-map", saida_audio,
         "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{total:.3f}", final])
    return final


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--renderizar", action="store_true", help="renderiza as cenas antes de montar")
    args = ap.parse_args()

    if args.renderizar:
        renderizar()
    mudo = juntar_video()
    narracao = montar_narracao()
    final = mixar(mudo, narracao)

    d = duracao(final)
    print(f"\nArquivo: {final}\nDuração: {d:.2f} s (limite {LIMITE:.0f} s)")
    if d > LIMITE:
        sys.exit("ERRO: o vídeo passou de 4 minutos.")
    print("OK: dentro do limite.")


if __name__ == "__main__":
    main()
