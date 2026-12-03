"""Exporta um vídeo de fala vertical com intervalos de manutenção e SRT opcional."""

import argparse
import json
import math
from pathlib import Path
import shutil
import subprocess
import tempfile


def intervalo(valor):
    try:
        inicio, fim = map(float, valor.split(":"))
    except ValueError as erro:
        raise argparse.ArgumentTypeError("Use INÍCIO:FIM em segundos.") from erro
    if not (math.isfinite(inicio) and math.isfinite(fim) and 0 <= inicio < fim):
        raise argparse.ArgumentTypeError("O fim precisa vir depois de um início não negativo.")
    return inicio, fim


def filtros(trechos, com_legendas):
    passos = []
    entradas = []
    for numero, (inicio, fim) in enumerate(trechos):
        tempo = f"start={inicio:.9f}:end={fim:.9f}"
        passos.extend([
            f"[0:v:0]setpts=PTS-STARTPTS,trim={tempo},setpts=PTS-STARTPTS[v{numero}]",
            f"[0:a:0]asetpts=PTS-STARTPTS,atrim={tempo},asetpts=PTS-STARTPTS[a{numero}]",
        ])
        entradas.append(f"[v{numero}][a{numero}]")
    passos.append("".join(entradas) + f"concat=n={len(trechos)}:v=1:a=1[v][audio]")
    quadro = (
        "[v]scale=w='max(2,trunc(min(1080,1920*dar)/2)*2)':"
        "h='max(2,trunc(min(1920,1080/dar)/2)*2)',setsar=1,"
        "pad=1080:1920:(ow-iw)/2:(oh-ih)/2,"
        "fps=30,format=yuv420p"
    )
    if com_legendas:
        quadro += ",subtitles=legendas.srt:force_style='FontSize=14,Outline=2,MarginV=56'"
    passos.append(quadro + "[video]")
    return ";".join(passos)


def exportar(args):
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        raise ValueError("Disponibilize FFmpeg e FFprobe no PATH.")
    origem = args.video.resolve(strict=True)
    destino = args.saida.resolve()
    if destino.suffix.lower() != ".mp4" or destino.exists():
        raise ValueError("Escolha um novo caminho com extensão .mp4.")
    legenda = args.legendas.resolve(strict=True) if args.legendas else None

    consulta = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", str(origem)],
        text=True,
    )
    dados = json.loads(consulta)
    tipos = {trilha["codec_type"] for trilha in dados["streams"]}
    if not {"video", "audio"} <= tipos:
        raise ValueError("O vídeo de origem precisa ter imagem e áudio.")
    duracao = float(dados["format"].get("duration", "nan"))
    if not math.isfinite(duracao) or duracao <= 0:
        raise ValueError("Não foi possível determinar a duração do vídeo.")
    trechos = args.trecho or [(0.0, duracao)]
    fim_anterior = 0.0
    for inicio, fim in trechos:
        if inicio < fim_anterior or fim > duracao:
            raise ValueError("Use trechos em ordem, sem sobreposição e dentro do vídeo.")
        fim_anterior = fim

    with tempfile.TemporaryDirectory(prefix=".reel-", dir=destino.parent) as pasta:
        trabalho = Path(pasta)
        if legenda:
            shutil.copyfile(legenda, trabalho / "legendas.srt")
        subprocess.run(
            ["ffmpeg", "-hide_banner", "-loglevel", "error", "-nostdin", "-i", str(origem),
             "-filter_complex", filtros(trechos, bool(legenda)),
             "-map", "[video]", "-map", "[audio]", "-c:v", "libx264",
             "-preset", "fast", "-crf", "20", "-c:a", "aac", "-b:a", "160k",
             "-movflags", "+faststart", "reel.mp4"],
            cwd=trabalho, check=True,
        )
        # Abre em modo exclusivo para preservar versões geradas por outra execução.
        with (trabalho / "reel.mp4").open("rb") as pronto, destino.open("xb") as saida:
            try:
                shutil.copyfileobj(pronto, saida)
                saida.flush()
            except BaseException:
                destino.unlink()
                raise
    print(destino)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path)
    parser.add_argument("--saida", type=Path, required=True)
    parser.add_argument("--trecho", type=intervalo, action="append", help="Intervalo INÍCIO:FIM.")
    parser.add_argument("--legendas", type=Path, help="SRT em UTF-8 com os tempos finais.")
    args = parser.parse_args()
    try:
        exportar(args)
    except (ValueError, OSError, subprocess.CalledProcessError) as erro:
        parser.exit(1, f"Exportação interrompida. {erro}\n")


if __name__ == "__main__":
    main()
