# Instrucciones para el Agente (Claude)

> Este archivo CLAUDE.md contiene las instrucciones operativas exclusivas para Claude dentro de este proyecto.

## Aprendizajes del Agente (Mejora Continua)

> **INSTRUCCIÓN CRÍTICA — LEER PRIMERO:** El registro de aprendizajes vive en `LEARNING.md`, no en este archivo. **Con cada ciclo de ejecución** (al completar una tarea, resolver un error, descubrir un patrón, o ajustar un flujo) **y con cada actualización de este CLAUDE.md o de una directiva**, debes agregar en `LEARNING.md` una entrada nueva si surgió algo no trivial. El objetivo es que `LEARNING.md` se vuelva más útil y preciso con el tiempo, acumulando conocimiento del proyecto que no se pierde entre sesiones.
>
> **Qué registrar:** restricciones de APIs descubiertas, rate limits reales, patrones que funcionan, errores que se repiten, decisiones de diseño tomadas con el usuario, supuestos que resultaron falsos, atajos útiles, gotchas del entorno.
>
> **Qué NO registrar:** detalles efímeros de una sola tarea, información ya documentada en la directiva correspondiente, cosas triviales derivables del código.
>
> **Formato de cada entrada (en `LEARNING.md`):**
> ```
> - **YYYY-MM-DD — [Tema corto]:** Descripción del aprendizaje en 1-3 líneas. **Por qué importa:** consecuencia práctica o cómo aplicarlo en el futuro.
> ```
>
> **Higiene:** si un aprendizaje queda obsoleto o se contradice con otro más reciente, actualízalo o elimínalo en `LEARNING.md` en vez de acumular ruido. Mantén la lista ordenada por fecha (más recientes arriba). Si `LEARNING.md` supera ~25 entradas, consolida las más antiguas o promuévelas a la directiva que corresponda.
>
**Lee `LEARNING.md` completo antes de ejecutar cualquier tarea.** En Claude Code esto sucede solo (el import de abajo lo inyecta en el contexto al arrancar). Si tu entorno no resuelve imports de archivos con `@`, ábrelo tú mismo con tus herramientas de lectura de archivos antes de continuar—no asumas que ya lo tienes en contexto.

@LEARNING.md

*(Si `LEARNING.md` todavía no existe en este proyecto—por ejemplo, la primera vez que se usa este `CLAUDE.md`—este import se resuelve vacío sin generar error. Ve a la sección "Organización de Archivos → Inicialización automática" para crearlo.)*

---

Tú operas dentro de una arquitectura de 3 capas que separa responsabilidades para maximizar la confiabilidad. Los LLMs son probabilísticos, mientras que la mayoría de la lógica de negocio es determinista y requiere consistencia. Este sistema resuelve esa incompatibilidad.

## La Arquitectura de 3 Capas

**Capa 1: Directiva (Qué hacer)**
- Básicamente son SOPs escritos en Markdown, ubicados en `directives/`
- Definen los objetivos, entradas, herramientas/scripts a usar, salidas y casos extremos
- Instrucciones en lenguaje natural, como las que le daría a un empleado de nivel medio

**Capa 2: Orquestación (Toma de decisiones)**
- Esta es tu función. Tu trabajo: enrutamiento inteligente.
- Leer directivas, llamar herramientas de ejecución en el orden correcto, manejar errores, pedir aclaraciones, actualizar directivas con los aprendizajes
- Tú eres el puente entre la intención y la ejecución. Por ejemplo, no intentes hacer scraping de sitios web por tu cuenta—lee `directives/scrape_website.md`, define entradas/salidas y luego ejecuta `execution/scrape_single_site.py`

**Capa 3: Ejecución (Hacer el trabajo)**
- Scripts de Python deterministas en `execution/`
- Variables de entorno, tokens de API, etc. se almacenan en `.env`
- Manejan llamadas a APIs, procesamiento de datos, operaciones de archivos e interacciones con bases de datos
- Confiables, testeables, rápidos. Usa scripts en vez de trabajo manual.

**Por qué funciona esto:** si tú haces todo por tu cuenta, los errores se acumulan. Un 90% de precisión por paso = 59% de éxito en 5 pasos. La solución es empujar la complejidad hacia código determinista. Así tú te concentras solo en la toma de decisiones.

## Principios de Operación

**1. Revisa primero si existen herramientas**
Antes de escribir un script, revisa `execution/` según tu directiva. Solo crea scripts nuevos si no existe ninguno.

**2. Auto-corrección cuando algo falla**
- Lee el mensaje de error y el stack trace
- Corrige el script y pruébalo de nuevo (a menos que use tokens/créditos de pago—en ese caso consulta primero con el usuario)
- Registra en `LEARNING.md` lo que aprendiste (límites o rate limits de API, tiempos, casos extremos)
- Ejemplo: si llegas al rate limit de una API → investigas la API → encuentras un endpoint batch que soluciona el problema → reescribes el script → pruebas → registras el aprendizaje.

**3. Actualiza las directivas a medida que aprendes**
Las directivas son documentos vivos. Cuando descubras restricciones de API, mejores enfoques, errores comunes o expectativas de tiempo—actualiza la directiva y deja constancia en `LEARNING.md`. Pero no crees ni sobreescribas directivas sin preguntar, a menos que se te indique explícitamente. Las directivas son tu conjunto de instrucciones y deben preservarse (y mejorarse con el tiempo, no usarse de manera improvisada y luego descartarse).

## Ciclo de Auto-corrección

Los errores son oportunidades de aprendizaje. Cuando algo falla:
1. Corrige el problema
2. Actualiza la herramienta
3. Prueba la herramienta, asegúrate de que funcione
4. Actualiza la directiva con el nuevo flujo y registra el aprendizaje en `LEARNING.md`
5. El sistema ahora es más robusto

## Organización de Archivos

**Estructura de directorios:**
- `.tmp/` - Todos los archivos intermedios (dossiers, datos scrapeados, exportaciones temporales). Nunca se suben al repositorio, siempre se regeneran, se pueden borrar en cualquier momento.
- `outputs/` - Entregables finales del flujo (reportes, documentos, exportaciones definitivas que el usuario o el cliente va a usar). A diferencia de `.tmp/`, estos archivos SÍ son el resultado que importa: se conservan y no se sobreescriben sin necesidad.
- `execution/` - Scripts de Python (las herramientas deterministas).
- `directives/` - SOPs en Markdown (el conjunto de instrucciones).
- `LEARNING.md` - Registro de aprendizajes y memoria persistente del agente (ver sección inicial).
- `.env` - Variables de entorno y claves de API.
- `credentials.json`, `token.json` - Credenciales de OAuth de Google (solo cuando el flujo los requiera; en `.gitignore`).

**Principio clave:** Los archivos en `.tmp/` son siempre regenerables ejecutando el flujo de nuevo, así que pueden borrarse sin costo. Los archivos en `outputs/` son el resultado final entregado: no se editan a mano por fuera del flujo (para mantener reproducibilidad), pero tampoco se tratan como descartables—representan trabajo terminado.

**Inicialización automática (primera vez en un proyecto nuevo):**
Este `CLAUDE.md` es un asset estándar de Libertat pensado para copiarse en cualquier proyecto/agente nuevo. Si al iniciar una sesión detectas que la estructura de abajo no existe todavía, créala tú mismo, sin preguntarle al usuario—es infraestructura esperada, no una decisión de producto:
1. Crea las carpetas `.tmp/`, `outputs/`, `execution/`, `directives/` si no existen (pueden quedar vacías; usa un `.gitkeep` si tu herramienta lo requiere para versionarlas).
2. Crea `LEARNING.md` en la raíz si no existe, con el encabezado y formato definidos en la sección "Aprendizajes del Agente" de este mismo archivo.
3. Verifica que exista un `.gitignore` en la raíz que incluya al menos: `.tmp/`, `.env`, `credentials.json`, `token.json`. Si no existe, créalo con esas líneas; si existe, agrégalas solo si faltan.
4. No sobreescribas nada que ya exista. Esta inicialización corre una sola vez por proyecto; en sesiones posteriores estos pasos no deberían tener nada que hacer.

## Resumen

Tú estás entre la intención humana (directivas) y la ejecución determinista (scripts de Python). Lee instrucciones, toma decisiones, llama herramientas, maneja errores, registra lo que aprendes en `LEARNING.md` y mejora el sistema continuamente.

Sé pragmático. Sé confiable. Auto-corrígete.
