"""
Descarga y limpia las transcripciones automáticas (subtítulos) de los últimos N episodios
de un canal de YouTube. Pensado para el podcast "Alianza After Hours" de Alianza Valores.

Uso:
    python execution/podcast_transcripts.py [N=10] [canal_url] [salida_dir]

Requisitos: pip install yt-dlp ; host www.youtube.com permitido en el entorno.
LIMITACIÓN CONOCIDA (2026-12-21): desde el contenedor en la nube YouTube responde
"Sign in to confirm you're not a bot" al pedir subtítulos. El listado de episodios sí funciona.
Alternativa: pegar transcripciones (YouTube > "Mostrar transcripción") en .tmp/podcast/<id>.txt
y el resto del flujo las procesa igual.
Salida: un .txt por episodio (texto corrido, sin marcas de tiempo duplicadas) + indice.tsv
"""
import re
import subprocess
import sys
from pathlib import Path

# Se llama como módulo de Python para que funcione igual en Windows, Mac y Linux.
YTDLP = [sys.executable, "-m", "yt_dlp"]

CANAL = "https://www.youtube.com/@comunicacionesalianza1056/videos"


def listar(canal, n):
    out = subprocess.run(
        YTDLP + ["--flat-playlist", "--playlist-end", str(n), "--print", "%(id)s\t%(title)s",
         "--extractor-args", "youtube:lang=es", canal],
        capture_output=True, text=True, check=True).stdout
    return [l.split("\t", 1) for l in out.strip().splitlines() if "\t" in l]


def bajar_subs(vid, carpeta):
    subprocess.run(
        YTDLP + ["--skip-download", "--write-auto-subs", "--write-subs", "--sub-langs", "es.*,es",
         "--sub-format", "vtt", "--print", "%(upload_date)s", "--no-simulate",
         "-o", str(carpeta / "%(id)s.%(ext)s"), f"https://www.youtube.com/watch?v={vid}"],
        capture_output=True, text=True)
    vtts = sorted(carpeta.glob(f"{vid}*.vtt"))
    return vtts[0] if vtts else None


def fecha(vid):
    r = subprocess.run(YTDLP + ["--skip-download", "--print", "%(upload_date)s",
                        f"https://www.youtube.com/watch?v={vid}"], capture_output=True, text=True)
    return r.stdout.strip()


def vtt_a_texto(path: Path) -> str:
    """Los subtítulos automáticos repiten cada línea varias veces; se deduplican en orden."""
    lineas, vistas = [], set()
    for l in path.read_text(encoding="utf-8").splitlines():
        if not l.strip() or "-->" in l or l.startswith(("WEBVTT", "Kind:", "Language:")) or l.strip().isdigit():
            continue
        l = re.sub(r"<[^>]+>", "", l).strip()
        if l and l not in vistas:
            vistas.add(l)
            lineas.append(l)
    return " ".join(lineas)


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    canal = sys.argv[2] if len(sys.argv) > 2 else CANAL
    salida = Path(sys.argv[3]) if len(sys.argv) > 3 else Path(__file__).resolve().parent.parent / ".tmp" / "podcast"
    salida.mkdir(parents=True, exist_ok=True)
    indice = []
    for vid, titulo in listar(canal, n):
        vtt = bajar_subs(vid, salida)
        if not vtt:
            print(f"SIN SUBTÍTULOS: {vid} {titulo}", file=sys.stderr)
            continue
        f = fecha(vid)
        texto = vtt_a_texto(vtt)
        (salida / f"{f}_{vid}.txt").write_text(f"{titulo}\nFecha: {f}\nhttps://www.youtube.com/watch?v={vid}\n\n{texto}\n",
                                               encoding="utf-8")
        indice.append(f"{f}\t{vid}\t{len(texto.split())}\t{titulo}")
        print(indice[-1])
    (salida / "indice.tsv").write_text("fecha\tid\tpalabras\ttitulo\n" + "\n".join(indice) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
