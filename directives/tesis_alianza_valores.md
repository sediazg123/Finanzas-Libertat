# Directiva: Tesis de inversión de Alianza Valores (podcast "Alianza After Hours")

## Objetivo
Cada cierto tiempo (sugerido: mensual, o cuando Sergio lo pida), resumir la tesis de inversión de
Alianza Valores a partir de los últimos 10 episodios del podcast y contrastarla con el Endowment de Libertat.

## Entradas
- Canal: https://www.youtube.com/@comunicacionesalianza1056/videos (episodios "AAH #NNN").
- Spotify (mismo podcast): https://open.spotify.com/show/1ELKTNsOhqx6kztoWnQgbC
- Correr en el PC de Sergio (YouTube no bloquea ahí):
  `pip install yt-dlp` y luego `python execution/podcast_transcripts.py 10`. Subir los .txt de `.tmp/podcast/`
  a SharePoint (carpeta Podcasts del canal Libertat Administrativo) para que Claude los lea con el conector.
- Estado del Endowment (pestaña Endowment del libro Resumen de Facturas vigente).

## Flujo acordado (2026-12-21): Duet baja, Finanzas analiza
- **Claude Duet** (corre en el PC de Sergio, YouTube no lo bloquea) baja las transcripciones y las sube como .txt
  a SharePoint: `Administrativo 2026/Podcasts/` del canal Libertat Administrativo
  (URI: `file:///b!o4eweXJCZ0q__CLPulAxeaUNXTGbOihFvyAXjWv-a-gRlKRX1X1XQbkuScoIPr6N/Administrativo 2026/Podcasts`).
  Nombre: `AAAA-MM-DD - AAH NNN - <título>.txt` y `AAAA-MM-DD - Entre Amigos - <título>.txt`.
- Duet tiene programada la subida mensual: día 1 de cada mes, ~3:17 PM, desde el 1-ene-2027 (Alianza + Entre Amigos).
- **Esta sesión** lista la carpeta con `read_resource`, lee los episodios nuevos (subagentes en paralelo, ~3 por lector)
  y produce el informe. No hace falta que Sergio copie nada.

## Herramienta (respaldo)
`python -I execution/podcast_transcripts.py 10` → `.tmp/podcast/<fecha>_<id>.txt` + `indice.tsv`.

## Pasos
1. Listar los últimos 10 episodios y bajar transcripciones (ver limitación abajo).
2. Leer cada transcripción (en paralelo con subagentes si son muchas horas) y extraer por episodio:
   visión macro (Fed, BanRep, Brasil, Colombia), tasas, USD/COP, renta fija vs variable, Latam, recomendaciones concretas.
3. Sintetizar la tesis: qué se repite, qué cambió vs la revisión anterior, convicciones y riesgos.
4. Contrastar con el Endowment: posición Latam/DLTM (~50 % de Cibest, Sergio NO la va a aumentar),
   plan 2027 de llevar ~USD 350k a diversificar, meta 15 % en USD medida en COP.
5. Guardar el informe en `outputs/tesis_alianza_<AAAA-MM>.md` y registrar cambios de tesis en LEARNING.md.

## Limitaciones conocidas
- 2026-12-21: YouTube bloquea la descarga de subtítulos desde el contenedor ("confirm you're not a bot").
  El listado de episodios sí funciona. Opción: Sergio pega la transcripción de cada video
  (YouTube > "... > Mostrar transcripción") en `.tmp/podcast/<id>.txt`, o se corre el script en su computador.
- No es asesoría propia: es resumen de la opinión de un tercero; siempre separar "lo que dice Alianza" de "lo que implica para Libertat".
