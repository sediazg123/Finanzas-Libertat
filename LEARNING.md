# Registro de Aprendizajes del Agente

> Memoria persistente de Claude para este proyecto. Las reglas de cuándo y cómo registrar una entrada aquí viven en `CLAUDE.md` (sección "Aprendizajes del Agente"). Este archivo solo contiene el registro en sí.
>
> Formato de cada entrada:
> ```
> - **YYYY-MM-DD — [Tema corto]:** Descripción del aprendizaje en 1-3 líneas. **Por qué importa:** consecuencia práctica o cómo aplicarlo en el futuro.
> ```
> Orden: más recientes arriba. Si se supera ~25 entradas, consolida o promueve a la directiva correspondiente.

### Registro

- **2026-12-22 — Cerebro financiero: ritmo semanal y fuentes:**
  - **Rol:** Sergio quiere que Claude sea el analista financiero principal, enfocado en Movimientos Consolidado, Flujo de caja y Endowment. Quiere análisis, no automatizaciones.
  - **Revisión semanal:** los **lunes a las 7:40 a. m. de Colombia**, con la tarea `trig_01KehuFfK2SoimVtRJvStgqC`, que dispara en esta misma sesión. No sábados, porque ese día el PC de Sergio suele estar apagado.
  - **Dónde vive:** la directiva está en `directives/cerebro_financiero.md` y la memoria en `estado/`.
  - **Duet:** le pregunta a esta sesión lo financiero.
  - **Valores Bancolombia:** está en Outlook › Administrativo › "Valores Bancolombia" (lrueda@, mrorozco@, ritrojas@ bancolombia.com.co).
  - **Fernando:** escribe desde contadorfernandocuellar@gmail.com.
  - **Históricos:** `Movimientos Historicos.xlsx` y `Estados Financieros Oficiales por año/` están en la carpeta de seguimiento del canal.

  **Por qué importa:** cualquier sesión arranca leyendo `estado/`. Los datos crudos nunca se suben.
- **2026-12-22 — Excel (caja) contra EEFF (causación):** los ingresos del Excel cuadran con los EEFF en 2021 y 2024. En 2022/2023 hay un corte de ±9,6 y en 2025 una diferencia de −111 por la cartera al cierre. El impuesto oficial de 2025 fue de 761,5 (20 % de los ingresos), contra 47,8 en 2024. **Por qué importa:** para márgenes oficiales se usan los EEFF; el Excel sirve para la mezcla y el detalle. El impuesto de 2025 queda pendiente de explicar con Fernando.
- **2026-12-22 — Comparativos es la vista personal de márgenes de Sergio:** La pestaña 8 es para su uso personal. Revisa ahí que los márgenes se mantengan y busca entender qué pasó cada año. Quiere que Claude haga ese análisis a futuro. Línea base al 22-dic (2026 incluye el presupuesto de diciembre):
  - **Margen bruto:** pasó de 73 % en 2021 a 85 % en 2025 y 82 % en 2026.
  - **Gasto operacional sobre ventas:** 18 % en 2023, 44 % en 2025 y 45 % en 2026.
  - **Margen operacional:** 40,5 % en 2025 y 36,6 % en 2026.
  - **Margen neto:** 35,6 % en 2025 y 13,8 % en 2026. La caída de 954 M se explica por −564 M de lo operativo, −509 M del Endowment y +120 M de impuestos.

  **Por qué importa:** en cada cierre (mensual o trimestral) hay que comparar contra esta línea base y explicar las variaciones por causa: ventas, mezcla de clientes, gasto fijo, Endowment e impuestos.
- **2026-12-22 — Criterios de Sergio para leer el Flujo de caja:**
  - **Presupuesto = Real:** al cerrar cada mes deja ambas columnas iguales, a propósito. El presupuesto original de 2027 vive en la pestaña "PPTO 2027" y no se toca.
  - **Salario contra dividendo:** su "salario equivalente" son 13.175.129 al mes (sus gastos promedio). Lo que el Gasto Personal pase de eso lo toma como dividendo.
  - **Raúl:** tiene un vesting de 1 % al año hasta llegar al 5 %; en diciembre de 2026 completa el 2 %. Se provisiona como "Accionistas 2 %" sobre el total de recursos. El acuerdo no está formalizado (asunto legal personal de Raúl; no opinar más allá de remitirlo a un abogado o a Fernando).
  
  **Por qué importa:** no tratar Presupuesto = Real como un error. La utilidad "nueva" depende del criterio de salario contra dividendo.
- **2026-12-22 — Flujo de caja: el cash inicial de 2027 es el presupuesto de diciembre:**
  - Los 964,1 M del PPTO 2027 son `Flujo de caja!X83`, la Liquidez Caja *presupuestada* para diciembre. Supone que el CSC (381 M) y otros ~80 M entran antes del 31-dic. El real al 21-dic es 413 M.
  - "Liquidez Caja" (fila 83) = Ahorros + Fiducuenta. El Endowment de la fila 82 (`Endowment!M3`) no incluye Fiducuenta.
  
  **Por qué importa:** si el pago del CSC se corre a enero, cambia el arranque de caja de 2027. Hay que confirmar la fecha con Sergio y Paula. El detalle completo y los errores de la columna AE están en `docs/libro_resumen_facturas.md`.
- **2026-12-21 — Ficha Fidurenta (corte 30-nov-2026):**
  - **Duración:** 0,62 años, con 49 % a 1–3 años y 3,4 % a más de 5. Es más largo que Fiducuenta, pero sigue siendo de corto plazo.
  - **Pacto de permanencia:** según el tipo, va de 30 a 359 días. Retirar antes cuesta entre 0,1 % y 1 %.
  - **Rentabilidad y comisión del Tipo30:** comisión de 1,36 %. Rentó 11,8 % en el último mes, 13,6 % en 6 meses y 9,9 % en el último año, con volatilidad de 0,77 %.
  
  **Por qué importa:** es un escalón intermedio entre Fiducuenta y los TES. Rinde ~1–2 pp más, pero no sustituye la apuesta en TES a 10 años, que tiene ~10 veces más duración.
- **2026-12-21 — Caja PPTO 2027 (versión con cifra de Paula):** Caja inicial de 964,1 M (dato de Paula en el chat de Teams, digitado a mano en B5). Por mes queda así:
  - Puntos bajos: febrero 492 M, abril 488 M y **agosto 447 M, el mínimo del año**.
  - Octubre sube a 2.488 M y diciembre cierra en 2.256 M.
  - Ojo: el IVA de diciembre (−91,8) suma caja, un error que ya se sabía.

  Sergio tiene ~70 M personales de respaldo. Los TES se negocian en lotes de 500 M nominales. **Por qué importa:** antes de octubre la caja operativa no alcanza para un lote de TES sin quedarse sin colchón.
- **2026-12-21 — Ficha Fiducuenta (corte 30-nov-2026):**
  - **Riesgo de tasa casi nulo:** duración de 0,33 años; el 59 % vence a menos de 180 días y no hay nada a más de 5 años. Los TES de MinHacienda son solo el 7 %, y el 11 % está atado a la IBR.
  - **Sin riesgo cambiario:** el 11,6 % en dólares está cubierto con NDF, así que la exposición neta es de 0,28 %.
  - **Costo y rentabilidad:** comisión del 1,51 % E.A. Rentó 10,8 % E.A. el último mes y 9,7 % en el último año. Retiro con preaviso de 3 días hábiles.
  
  **Por qué importa:** Fiducuenta no captura la valorización de los TES a 10 años. Su rentabilidad sigue a las tasas cortas, así que baja cuando el BanRep recorta. Para la caja operativa es el vehículo correcto; la apuesta de duración va en otra parte.
- **2026-12-21 — Podcasts: Duet baja, Finanzas analiza (flujo que funcionó):** Claude Duet corre en el PC de Sergio y sube las transcripciones a SharePoint, en `Administrativo 2026/Podcasts`; esta sesión las lee con `read_resource`, usando 4 subagentes en paralelo de ~3 episodios cada uno (~2 min). La primera tesis quedó en `docs/podcasts/tesis_alianza_2026-12.md`. **Por qué importa:** es el camino para todas las revisiones periódicas. Duet sube los episodios nuevos el día 1 de cada mes. Los pronósticos de corto plazo de Alianza cambian mucho; hay que pesar la dirección de largo plazo, no los niveles.
- **2026-12-21 — YouTube bloquea subtítulos desde la nube:** Con www.youtube.com permitido, `yt-dlp --flat-playlist` lista los episodios, pero pedir subtítulos devuelve "Sign in to confirm you're not a bot" (IP de datacenter). No hay versión del podcast en Spotify/Apple encontrable. **Por qué importa:** para la tesis de Alianza hace falta que Sergio pegue las transcripciones o correr `execution/podcast_transcripts.py` en su computador; no intentar saltarse la verificación de bots.
- **2026-12-21 — Respuestas de Sergio sobre el Endowment:**
  - **Renta Liquidez USD:** cuadra con Ahorros. Las entradas suman −392.768.496 (saldo inicial + retiro Cibest + adición). La rentabilidad de −38 M sale de que se retiraron 354,5 M.
  - **Neuberger / CBU7:** CBU7 se vendió el 23-nov-2026 a 142,4795 × 385, con neto USD 54.690,05 y comisión 164,56.
  - **Dividendo DLTM:** se reinvirtió.
  - **Posición Latam (DLTM):** responde a la tesis de Alianza Valores (Latam ×2–×3 al 2039). No se va a aumentar. Para 2027 el plan es llevar ~1.200 M (~USD 350k) al Endowment para diversificar, según se cumpla el presupuesto.
  - **Meta del 15 %:** es en dólares, pero se mide en pesos porque los ingresos son en pesos. Se espera diversificar en monedas con clientes de Ecuador, Guatemala y Perú.
  - **Comparación con 2025:** el Endowment rentó ~330 M.
  - **Rentabilidad mensual (P3:P14):** sale de diferencias de saldos. Cada fin de mes la fórmula de P14 (total menos los meses anteriores) se copia al mes siguiente y el mes que cierra se congela como valor.
  - **TRM (M4):** Sergio la actualiza a mano consultando dolar.setfx.co.
  - **Caja esperada:** cierre de 2026 ≈ 997 M; diciembre de 2027 ≈ 2.000 M.
  
  **Por qué importa:** no reabrir estas preguntas. Cualquier recomendación de inversión se evalúa contra la meta en USD y el plan de diversificación de 2027.
- **2026-12-21 — Misión periódica: tesis de inversión de Alianza Valores:** Sergio pide revisar los últimos 10 episodios del podcast "Alianza After Hours" (YouTube @comunicacionesalianza1056) y resumir la tesis de inversión. Debe repetirse de forma periódica. **Por qué importa:** es insumo para decidir las posiciones del Endowment. Hace falta una directiva y un script para traer las transcripciones.
- **2026-12-21 — Endowment: corto plazo vs largo plazo:** Fiducuenta y Renta Liquidez son de **corto plazo**: plata para la operación de los próximos ~6 meses. Cibest Capital (Miami) es de **largo plazo**: no se espera usar en al menos 1 año. **Por qué importa:** para calcular runway y liquidez solo cuenta el corto plazo (Ahorros + Fiducuenta + Renta Liquidez). Cibest no se proyecta como caja operativa.
- **2026-12-21 — Cruce Fiducuenta (Endowment) vs transferencias de Ahorros:** El libro de Fiducuenta y las transferencias de Ahorros con TIPO "Fiducuenta" cuadran mes a mes, salvo en enero (+100 M), junio (−120 M), julio (−179 M), octubre (−10 M) y noviembre (+18 M). Los retiros de Renta Liquidez USD de junio y julio aparecen en Ahorros con TIPO "Fiducuenta". **Por qué importa:** este cruce sirve como control semanal. Las diferencias hay que explicarlas con Sergio y Paula antes de dar el saldo como bueno.
- **2026-12-21 — Compras "Por identificar" en la TC Nueva:** Las notificaciones de la tarjeta antigua le llegaban a Sergio, y él las reenviaba a Contabilidad indicando si eran gasto personal. Las de la TC Nueva llegan directo a contabilidad@libertat.co, así que ese filtro se perdió y las compras "Por identificar" van a aumentar. Sergio lo va a hablar con Paula. **Por qué importa:** en cada revisión semanal hay que listar las partidas "Por identificar" con fecha y valor, para que Sergio las reconozca rápido.
- **2026-12-21 — Estandarización de nombres: ya está en manos de Paula:** Variantes como "Tarjeta de Credito Nueva"/"Tarjeta Credito Nueva" o "MuRal"/"Mural" ya las habló Sergio con Paula. **Por qué importa:** no insistir en señalarlas; el script las sigue normalizando con `catalogo.json` mientras tanto.
- **2026-12-21 — Gasto Personal = "sueldo" de Sergio, por diseño (Régimen SIMPLE):** Libertat está en el Régimen SIMPLE, y en ese régimen Sergio, como accionista, no puede ser empleado. Por eso sus gastos personales se registran como CC "Gasto Personal" y hacen las veces de su sueldo, con eficiencia tributaria y de seguridad social como persona natural. **Por qué importa:** es una decisión deliberada, no un desorden. En los análisis se muestra como "Salario Sergio" dentro de gastos operacionales, sin recomendar convertirlo en nómina. Sí se puede opinar sobre el monto y su estabilidad mes a mes.
- **2026-12-21 — Diferencias de cuadre con la Sucursal Virtual son normales:** Bancolombia, en la cuenta y en las tarjetas, aplica los cobros al saldo antes de mostrar el detalle del movimiento. Por eso, el viernes en que Paula actualiza, la suma del Excel y el saldo de la SV suelen diferir. **Por qué importa:** una diferencia de cuadre no es un error en sí misma. Solo hay que alertar si persiste de una semana a otra o si no se explica por movimientos pendientes de reflejar.
- **2026-12-21 — Fuentes de información del proyecto (definidas por Sergio):**
  - Transcripciones de reuniones de Teams con Fernando Cuéllar (contador).
  - Correos con Fernando y con Paula Aldana (líder administrativa y financiera).
  - Chats del canal de Teams "Libertat Administrativo".
  - El chat de WhatsApp "Libertat Contabilidad".
  - Los archivos del canal (carpeta "Archivos de seguimiento - Facturas y Pendientes").
  - Los podcasts Alianza Valores y Entre Amigos (YouTube) y otros de inversiones.
  - Correos con Leonardo Rueda y Martha Orozco (Valores Bancolombia).
  
  **Por qué importa:** antes de concluir algo, cruzar con estas fuentes. WhatsApp no tiene conector: Sergio debe exportar el chat o pegarlo.
- **2026-12-21 — Libro vigente 2026 y cómo leerlo:** El libro de trabajo ahora es `Resumen de Facturas 2026 - Dic TC2.xlsx`, en la misma carpeta del canal. Tiene la columna nueva "NIVEL DE CONFIANZA" en Ahorros y en la TC Nueva, y datos hasta el 18-dic. Un archivo recién subido puede no aparecer en `sharepoint_search` porque el índice tarda. **Por qué importa:** leerlo por ruta con `read_resource`: `file:///<driveId del sitio>/Administrativo 2026/Archivos de seguimiento - Facturas y Pendientes/<nombre>.xlsx?as=file`, omitiendo "Documentos compartidos". El driveId del sitio es `b!o4eweXJCZ0q__CLPulAxeaUNXTGbOihFvyAXjWv-a-gRlKRX1X1XQbkuScoIPr6N`.
- **2026-12-21 — El repositorio es la memoria del proyecto:** El proyecto vive en GitHub, en `sediazg123/finanzas-libertat`. El contenedor de la nube se reinicia y borra todo lo que no esté en el repositorio; ya pasó una vez y se perdió el trabajo. **Por qué importa:** al terminar cada tarea hay que hacer commit y push de directivas, scripts y `LEARNING.md`. Los datos reales (`.xlsx`, `.csv`, `outputs/`) están en `.gitignore` y nunca se suben.
- **2026-12-18 — PPTO 2027 (archivo 2027, hoja "PPTO 2027"):** Ventas 2027 por 4.797 M. F. Bancolombia (blanco, filas 7-8) suma 1.297, las recompras (amarillo, filas 9-20) 2.000 y los nuevos (naranja, filas 21-28) 1.500. De los nuevos, 472 son un "plug" sin cliente asignado y todos caen en octubre. Errores encontrados:
  - La celda T9 suma `O7:O16` y deja por fuera BCP, Bolivariano, BanRegio e IFS.
  - Las celdas U8:U10 están escritas a mano y ya no se actualizan.
  - BCP y BanRegio quedan sin costo.
  - El IVA de diciembre suma caja.
  - La TRM está metida dentro de las fórmulas.
  
  **Por qué importa:** con 148 M/mes de gasto operacional, el punto de equilibrio está en unos 2.700-2.900 M de ventas. Solo con F. Bancolombia la caja queda negativa desde agosto.
- **2026-12-18 — Descargar el Excel original desde SharePoint:** `read_resource` con `?as=file` al final del URI `file:///` guarda el `.xlsx` binario completo, con colores y fórmulas, en una ruta local. Así se evita el corte de ~190.000 caracteres de la lectura como texto. **Por qué importa:** para analizar libros completos o leer colores de celda, siempre descargar el archivo con `?as=file` y procesarlo con openpyxl.
- **2026-12-07 — `pd.NaT` pasa el filtro `isinstance(datetime)`:** Al filtrar las filas válidas con `isinstance(x, datetime)`, `pd.NaT` cuenta como fecha válida. Por eso las filas de cuadre de Paula ("Saldo Movimientos") se colaban como movimientos y duplicaban los totales. **Por qué importa:** filtrar con `pd.to_datetime(..., errors="coerce").notna()`. Además, cada hoja de Paula trae al final un bloque de cuadre (Saldo Movimientos vs Saldo SV) que no es un movimiento.
- **2026-12-07 — Convenciones de registro de Paula:** Las ventas se registran sin IVA. El IVA cobrado va aparte como Impuestos/IVA en positivo y la Rete IVA en negativo. El pago de la tarjeta aparece en las dos hojas: en Ahorros en negativo y en la TC en positivo, ambos como Gastos/Administrativo/PROYECTO "Tarjeta Credito", así que neto da cero. Gasto Personal es el salario de Sergio; los "Reembolso" positivos son plata que Sergio devuelve. **Por qué importa:** estas reglas ya están en `execution/catalogo.json` y en `directives/analisis_financiero.md`. No clasificar por intuición.
- **2026-12-07 — Script validado contra el consolidado manual:** `execution/analisis_financiero.py` reproduce peso a peso la hoja "Movimientos Consolidado" de enero a noviembre de 2026. **Por qué importa:** el consolidado del sábado ya no hace falta hacerlo a mano.
- **2026-11-17 — Regla de oro: el Flujo de Caja original es solo lectura:** Sergio pidió de forma explícita no modificar `Resumen de Facturas 2026/2027 (Flujo de Caja).xlsx`. Todo lo nuevo va en un archivo aparte, nuevo e independiente. **Por qué importa:** nunca usar `sharepoint_upload_file` con `replace` ni editar esos libros; solo leerlos.
- **2026-11-17 — Proceso real del flujo de caja (roles):** Cada viernes, Paula actualiza las hojas de Ahorros y de las tarjetas con todas las categorías y cuadra el saldo contra el banco. Los traslados entre cuentas, tarjetas y fondos los registra como "Transferencias entre Cuentas", así que no hay doble conteo. Los sábados, Sergio consolida a mano, rehace las tablas dinámicas y actualiza las proyecciones. **Por qué importa:** lo que se automatiza es la consolidación, el real por mes y las proyecciones, no la digitación de Paula.
- **2026-11-17 — Dónde viven los archivos y cómo se accede:** Los libros vigentes están en el sitio de SharePoint del canal de Teams "Libertat Administrativo" (`/sites/LibertatAdminsitrativo/Documentos compartidos/Administrativo 2026/Archivos de seguimiento - Facturas y Pendientes/`):
  - `Resumen de Facturas 2026 (Flujo de Caja) - 2.xlsx`: el año en curso.
  - `Resumen de Facturas 2027 (Flujo de Caja).xlsx`: está en construcción.
  
  El conector Microsoft 365 no tiene el permiso `Team.ReadBasic.All`, pero sí `Sites.Read.All` y `Files.ReadWrite.All`. **Por qué importa:** buscar los archivos con `sharepoint_search` en vez de navegar por Teams.
- **2026-08-05 — CLAUDE.md no se carga solo en Cowork:** A diferencia de Claude Code, Cowork no detecta `CLAUDE.md` por convención de archivo. **Por qué importa:** en Cowork hay que poner en "Folder instructions" algo como: "Lee y sigue `CLAUDE.md` en la raíz antes de cualquier tarea."

<!-- Agrega nuevas entradas arriba de esta línea. -->
