# Guía del libro "Resumen de Facturas 2026"

Documento de referencia: qué hace cada pestaña del libro con el que Sergio y Paula manejan las finanzas de Libertat. Se arma pestaña por pestaña, según lo explica Sergio. El libro es **solo lectura** para Claude.

Ubicación: canal de Teams "Libertat Administrativo" → Archivos → `Administrativo 2026/Archivos de seguimiento - Facturas y Pendientes/Resumen de Facturas 2026 - Dic TC2.xlsx`.

---

## Pestaña 2 — Cuenta de Ahorros
**Qué es:** los movimientos de la **única cuenta de ahorros de Libertat en Colombia** (Bancolombia).

**Quién y cuándo:** Paula la actualiza todos los viernes.

**Columnas:**
| Col | Campo | Significado |
|---|---|---|
| A | FECHA | Fecha del movimiento |
| B | RUBRO | Ingreso, Gastos, Impuestos o Transferencias entre Cuentas. Las transferencias son movimientos entre cuentas propias de Libertat: fondos de inversión colectiva (Fiducuenta, Renta Liquidez), cuenta en Cibest Miami, etc. |
| C | CENTRO DE COSTO | Centro de costo (cliente o área) |
| D | PROYECTO | Proyecto dentro del centro de costo |
| E | TIPO | Submovimiento dentro del proyecto |
| F | PROVEEDOR | Cliente, proveedor o trabajador que envía o recibe el dinero |
| G | CONCEPTO | Descripción breve |
| H | VALOR TOTAL | Positivo = entra, negativo = sale |
| I | CUENTA | Cuenta de origen ("Cuenta de Ahorros"). Sirve al consolidar en "Movimientos Consolidado" |
| J–M | Columnas de trabajo de Paula | Por ejemplo NIVEL DE CONFIANZA (Alto/Medio) y OBSERVACIONES. Son herramientas de Paula: las agrega o quita según le sirvan. No forman parte del modelo y no se deben usar como insumo fijo |

**Estructura especial:**
- **Fila 2:** saldo inicial del extracto al 31-dic del año anterior. No tiene RUBRO. El rótulo dice "SALDO FINAL 2024", pero es el de 2025.
- **Al final de la hoja:** bloque de cuadre "Cuentas | Saldo Movimientos | Saldo Cuenta SV". Compara `=SUM(H2:H…)` con el saldo de la Sucursal Virtual y debajo muestra la diferencia. No es un movimiento. Es normal que haya diferencia: Bancolombia descuenta el saldo antes de mostrar el detalle del movimiento.

## Pestaña 3 — Tarjeta de Credito Antigua
**Qué es:** los movimientos de la tarjeta de crédito "antigua" de Libertat. Sigue la **misma lógica y las mismas columnas** que Cuenta de Ahorros. Además tiene la columna J, COMPROBANTE, que casi nunca se usa.

**Contexto:** Libertat tiene 2 tarjetas de crédito.
- **Antigua:** se va a ir dejando de usar. La idea es **cancelarla en 2027**.
- **Nota — Gasto Personal:** Libertat está en el Régimen SIMPLE y Sergio, como accionista, no puede ser empleado. Sus gastos personales (CC "Gasto Personal") funcionan como su sueldo.
- **Nueva (LifeMiles):** está a nombre de Libertat, pero amparada a nombre de Sergio, para que las millas LifeMiles le sumen a él.

**Particularidades de los datos:**
- No hay filas con RUBRO "Ingreso". Los **pagos a la tarjeta** desde Ahorros entran como RUBRO Gastos, PROYECTO "Tarjeta Credito", con valor **positivo**. En Ahorros aparece el mismo pago en negativo.
- Cada compra genera una fila de **GMF (4x1000)** con proveedor DIAN. Eso explica que casi la mitad de las filas sean Impuestos.
- Las suscripciones que se comparten entre proyectos se reparten en varias filas, una por centro de costo, con el concepto "Proveedor - Proyecto". Ejemplos: OpenAI, Kapso, Supabase.
- **Fila 2:** saldo al 31-dic del año anterior.
- **Al final de la hoja:** el cuadre "Saldo Tarjeta". Compara el saldo según movimientos con el "Saldo Disponible SV" de la Sucursal Virtual.

## Pestaña 4 — Tarjeta Credito Nueva (LifeMiles)
**Qué es:** los movimientos de la tarjeta nueva. Usa la **misma lógica que la Tarjeta Antigua**.

**Para qué existe:** que las compras de Libertat le sumen millas LifeMiles a Sergio. Con la tarjeta antigua las millas se perdían porque no era de la franquicia LifeMiles.

**Arranque:** comenzó en diciembre de 2026 (primer movimiento el 2-dic). La idea es que reciba poco a poco todos los cobros recurrentes de la antigua.

**Particularidades de los datos:**
- **Fila 2:** no tiene fecha. Dice RUBRO "SALDO INICIAL 2026" con 20.000.000, que es el cupo inicial.
- **Columna CUENTA:** aparece escrita de dos formas, "Tarjeta Credito Nueva" y "Tarjeta de Credito Nueva". Para filtrar, usar la hoja de origen y no esa columna.
- **Compras no identificadas:** las que todavía no se reconocen quedan como Gasto Personal con proveedor "Por identificar".
- **Cuadre al final:** igual que la antigua, en la línea "Saldo Tarjeta" (saldo según movimientos frente al disponible en la Sucursal Virtual).

## Pestaña 5 — Movimientos Consolidado
**Qué es:** la **unión de las 3 pestañas anteriores**: Cuenta de Ahorros, Tarjeta Antigua y Tarjeta Nueva. Tiene las mismas 9 columnas, de FECHA a CUENTA.

**Quién y cuándo:** Sergio la arma copiando y pegando las 3 hojas como valores. No tiene fórmulas que la enlacen con ellas.

**Para qué sirve:** de aquí se alimentan las **3 tablas dinámicas de la pestaña "Flujo de caja"**.

**Validación (21-dic-2026):** coincide peso a peso con la suma de las 3 hojas de enero a diciembre. Solo falta el último movimiento de Ahorros: el traslado a Fiducuenta del 18-dic por −55 M, que es una transferencia entre cuentas. `execution/analisis_financiero.py` reproduce este consolidado de forma automática.

## Pestaña 6 — Endowment
**Qué es:** todas las cuentas donde Libertat pone recursos a rentar.

**Corto plazo (lado izquierdo):** recursos para la operación de los próximos ~6 meses.
- **Fiducuenta 2475 (A2):** libro de movimientos. Las adiciones van en negativo y los retiros en positivo. Al final están el saldo actual (D148), la rentabilidad con `XIRR` (D150) y la rentabilidad en pesos (D151).
- **Renta Liquidez COP 3992 (A153):** se usó como puente para enviar los recursos a Cibest (abril y mayo de 2026).
- **Renta Liquidez USD 0437 (A181):** fondo en dólares. Hoy tiene saldo 0.
- **Cuentas cerradas en 2026:**
  - Bancolombia Panamá (A199).
  - Renta Acciones Latam 1321 (A208) y 2142 (A224). Se liquidaron el 30-abr-2026 y ese dinero se llevó a Cibest.

**Largo plazo — Cibest Capital, Miami (F17):** recursos que no se espera usar en al menos 1 año.
- **F17:F44 — compras.** Precio × cantidad en USD, convertido a COP con la TRM de entrada (I19 = 3.640).
- **F51:F59 — ventas.** Valoración actual de cada posición ("venta sin ejecutar", con fecha `TODAY()`) y ganancia en USD y COP. Las posiciones ya cerradas (Neuberger y CBU7) tienen el precio de venta fijo.
- **K60/L60:** valor actual. **K61/L61:** valor invertido. **K62:L63:** ganancia y rentabilidad.

**Cuadro resumen (G2:N11):** saldo, tasa efectiva anual, rentabilidad y peso de cada cuenta.
- **Liquidez (M2):** Ahorros + Fiducuenta + Renta Liquidez.
- **Endowment USD (M3):** Cibest.
- **Neto total (H11).**
- **TRM manual (M4).**

**Rentabilidad mes a mes (O2:Q18):** valores escritos a mano mes por mes. Diciembre se calcula como el total del año menos los meses anteriores. También muestra la meta anual: 15 % sobre el monto inicial de 2026 (H14).

## Pestaña 7 — Flujo de caja (revisada 22-dic-2026, versión Dic TC2)

**Estructura de columnas.** Hay dos columnas por mes, B:Y, una de Presupuesto y otra de Real. Después vienen:
- AA: total del presupuesto.
- AC: total real.
- AB y AD: porcentaje sobre ventas.
- AE: margen por cliente (es `1 - costo/venta`; las filas 35 y siguientes tienen el "CV").

**Cómo se llenan los meses.** Los meses cerrados están pegados como valores y el Presupuesto quedó igual al Real. El mes en curso (diciembre) toma el Real con `GETPIVOTDATA` de 3 tablas dinámicas que salen de Movimientos Consolidado:
- V95: ingresos por CC.
- X95: costos y gastos por CC.
- Z95: impuestos por TIPO.

**Estructura de filas.**
1. **Ventas (6-33):** Cash Inicial (5) y ventas por cliente.
2. **Costos de ventas (35-62):** costos por cliente, en el mismo orden que las ventas.
3. **Resultado operativo:** Utilidad Bruta (63), Gastos Operacionales (64-70), Ganancia antes de impuestos (71), Impuestos (72-76: SIMPLE, Distritales, GMF, IVA) y Utilidad Operativa (77).
4. **Endowment y resultado total:** Rentabilidad del Endowment (78, sale de Endowment!P14) y Utilidad Total (79).
5. **Liquidez:** Deuda de TC (80), Total Recursos (81), Endowment (82, sale de `Endowment!M3`, que no incluye Fiducuenta) y **Liquidez Caja (83)**. La Liquidez Caja es la caja operativa: Ahorros más Fiducuenta.

**Controles que ya existen y funcionan:**
- AD91 compara la liquidez del Excel con la de Endowment!H11. El 21-dic la diferencia era de −0,28 M.
- AE96 y AE97 comparan la tabla dinámica contra Movimientos Consolidado y contra la Utilidad Operativa de diciembre. Ambas dan 0.

**Bloque de resultado (AA81:AD89):**
- Reserva de liquidación: −16 M.
- "Accionistas 2 %": −2 % de los recursos.
- "Dividendos": la parte de Gasto Personal que pasa de 13.175.129 al mes se suma de vuelta, para calcular una "Utilidad Operativa Nueva" (521 M, 20,9 %).

**Hallazgos (solo lectura; no se modificó nada):**
1. **El cash inicial de 2027 depende del presupuesto de diciembre.** X83 (presupuesto de diciembre) da 964,1 M, la cifra que se usa como cash inicial del PPTO 2027. Para llegar a ella deben entrar ~460 M más antes del 31-dic: CSC 381,1 M (X7 = 1.511.583.243 × 0,3 / 1,19), más Bi Guatemala, Experian y otros. El Real al 21-dic va en 413,3 M (Y83).
2. **Columna AE desalineada.** La fórmula de margen apunta a la fila de costo equivocada en estos clientes:

   | Fila | Cliente | Apunta a | Debería apuntar a | Efecto |
   |---|---|---|---|---|
   | 13 | Bi Guatemala | AE41 (GACSD) | AE42 | Muestra #DIV/0; su margen real es ~93 % |
   | 24 | BanRegio | AE56 | AE53 | |
   | 25 | Andi | AE57 | AE54 | |
   | 26 | KPMG | AE62 (Fasecolda) | AE55 | Muestra 68,7 %; el real es ~84 % |
   | 29 | Daviplata | AE62 | AE58 | |
   | 30 | Mina Camino Rojo | AE63 | AE59 | |
   | 31 | Casa Luker | AE64 | AE60 | |
   | 32 | IFS | AE66 | AE61 | |
3. **AM20 ("Otros", % costo / ventas)** usa `SUM(AC13:AC33)/AC6` (ventas reales sobre ventas reales) en vez de `AL20/AJ21`. Por eso marca 36,3 % en lugar de ~6,4 %, y AM21 suma 47,9 % en lugar de ~18,1 %.
4. **La deuda de TC de diciembre (X80)** lleva −40 M escritos a mano. Noviembre (W80) también está a mano.
5. **Etiqueta desactualizada:** la fila 69 dice "Certificaciones: B, Andi, Sistema B". En el PPTO 2027 dice "Andi, ISO 27001".
6. **Cómo trabaja Sergio los meses** (respuesta del 22-dic): el año arranca con todos los meses proyectados y las columnas de Real en cero. Durante el mes llena el Real con las tablas dinámicas. Al cerrar el mes pega todo como valores y deja Presupuesto = Real, para que la proyección de los meses siguientes parta del cierre. Por eso se pierde el presupuesto original. **En 2027 eso se resuelve con la pestaña "PPTO 2027"**, que guarda el presupuesto original sin tocar.

**Respuestas de Sergio (22-dic):**
- **Hallazgos 2 y 3:** corregidos por Sergio.
- **Pago del CSC:** ya entró a Fiducuenta. Queda pendiente consolidarlo.
- **Etiqueta de la fila 69:** Libertat sale de Sistema B este año.
- **AC86, "Dividendos":** 13.175.129 al mes son los gastos personales promedio de Sergio, que él toma como el costo empresa de su salario si Libertat estuviera en régimen ordinario. Todo lo que el Gasto Personal pase de esa cifra lo considera dividendo.
- **X80, deuda de TC:** los −40 M son el cupo total de las 2 tarjetas; la deuda se calcula como cupo menos disponible. Sergio corrigió un error en esa fórmula. El valor de noviembre (W80) lo escribe a mano para que cuadre el control AD91 a mitad de mes, por el rezago de Bancolombia. A fin de mes el control cuadra solo. Cuando se cancele la TC Antigua o cambie el cupo, hay que actualizar los 40 M.
- **AA82, reserva de liquidación (−16 M = 4 M × 2 × 2):** es para liquidar e indemnizar a todo el equipo si llegara a hacer falta. Sergio la estima como el costo mensual de la nómina. El equipo pasó a nómina en noviembre de 2026; debe subir en 2027.
- **AA83, "Accionistas 2 %":** reserva para Raúl (líder de producto), que tiene un vesting acordado de 1 % al año hasta llegar al 5 %. En diciembre de 2026 completa el 2 %. El acuerdo no está formalizado.

## Pestaña 8 — Comparativos (revisada 22-dic-2026)
Estado de resultados anual: 2021–2025 histórico (escrito a mano), 2026 tomado del total presupuestado de Flujo de caja (columna AA) y 2027–2029 proyectado.

**Columnas:**
- O:X: análisis vertical, cada rubro como % de las ventas.
- Z:AG: análisis horizontal, crecimiento año contra año.
- Fila 1: caja acumulada.

**Hallazgos (solo lectura):**
1. **La proyección 2027–2029 no conversa con el PPTO 2027.**
   - Las ventas crecen al ritmo de 2025 (AC4 = +54,6 % anual): 2027 da 3.859, 2028 da 5.966 y 2029 da 9.221. En 2026 las ventas cayeron −31,5 %, y el PPTO 2027 dice 4.828.
   - Los costos de ventas se proyectan con el promedio 2021–25 sobre ventas, y el gasto operacional con el % de 2025 (S66 = 44 %).
2. **El SIMPLE se proyecta como 30 % de la utilidad** (J71 = J67 × 0,3). El SIMPLE se calcula sobre los ingresos brutos, no sobre la utilidad. En 2026 fue 13 % de las ventas.
3. **"Otros ingresos" (rentabilidad del Endowment) se calcula como 10 % de la fila 1.** La fila 1 parte de 2026 con solo la utilidad neta acumulada (345 M) e ignora los ~3.000 M que ya existen. Por eso la rentabilidad proyectada queda muy baja: 35 M en 2027.
4. **2026 por cliente está incompleto.** Solo están enlazados el CSC Sin Fronteras (al CSC General) y "Bancolombia", que solo trae a Mural y deja fuera a Formador de Formadores (106,6 M). Experian, Bi, Fasecolda y los demás no tienen fila. El total sí cuadra porque I4 se toma directo del total.
5. **AD36:AD38 tienen #REF!:** las fórmulas de crecimiento de costos de 2026 dicen `=H36/#REF!-1`.
6. **La columna M ("Total") suma solo 2021–2025** y deja fuera 2026.
7. **Gastos operacionales 2026 (I66):** excluyen los "dividendos" de AC86. Es coherente con el criterio de Sergio. En 2025 la fila 76 muestra una recompra o dividendos de −150 M.

## Pestaña 9 — Facturas (revisada 22-dic-2026)
La maneja Paula. Columnas:
- A: fecha de elaboración.
- B: proyección de pago.
- C: número de factura.
- D: cliente.
- E: observaciones (la bitácora de cobro).
- F: % de desembolso.
- G: valor sin IVA.
- H: IVA.
- I: total.
- J: estado.
- K y L: % y valor de ReteIVA.
- M: neto a recibir.
- N: estado para contabilidad.

**Colores:** las filas en verde, amarillo, naranja y azul están al día (verde = pagada). Las filas en blanco con "Por confirmar" son propuestas que no se han actualizado; algunas están en standby y otras se cayeron. Según Sergio, CAF, Habitat y Banco Sol ya no van.

**Hallazgos del 22-dic (solo lectura):**
- **Total de la fila 90:** suma todo junto (pagadas, por cobrar y propuestas muertas), así que no sirve como indicador.
- **FE6 IFS (fila 28):** I y M están vacías. Faltan 47,8 M en el total y en el neto.
- **Fila 61 (Banco Popular, 53,5 M + IVA):** no tiene número de factura en C. Por las filas de abajo, debería ser la FE 313.
- **FE318 (30 % final del CSC, 453,5 M):** sigue como "Enviada". Sergio confirma que ya se pagó.
- **IVA a clientes del exterior:** en propuestas como Banco Sol, Cuscatlán, Pacífico y Habitat aparece IVA del 19 %. Las facturas del exterior ya emitidas (BI, Bolivariano, KPMG, BCP) van sin IVA, como exportación de servicios.
- **Cuscatlán:** dice USD 6.000 pero registra 65 M, que no cuadra con la TRM.
- **Cruce con el presupuesto de diciembre del Flujo de caja:**
  - Banco Popular por ~56 M (FE313 + FE291), Banregio 5,5 M, BCP 28,8 M y FE316 por 5 M no están en la proyección de diciembre. Son caja adicional en diciembre o enero.
  - Banco de Occidente por 4,5 M sí está proyectado en diciembre, pero la factura todavía no se ha emitido.
- **Respuestas de Sergio (22-dic):**
  - Banco Popular (~56 M), BCP (28,8 M) y Banregio se facturan en 2026, pero el pago entra en enero; ya están en el PPTO 2027, en enero.
  - El webinar de Banco de Occidente se cayó y pasa a 2027. Ojo: el presupuesto de diciembre del Flujo de caja todavía lo cuenta (4,5 M).
  - Cuscatlán, Banco del Pacífico y CAF se cayeron. "Centro de Inclusión Financiera" no se sabe qué es.
  - Las filas en blanco son recordatorios provisionales de Paula y suelen quedar desactualizadas. **No se deben usar como pipeline.**

## Pestaña 10 — Control Anticipos (revisada 22-dic-2026; corte de Paula: 18-dic)
**Estructura:**
- Resumen general (fila 6).
- Sección 1: análisis por persona (filas 9-37).
- Sección 2: detalle por anticipo (fila 41 en adelante), con gastos por tipo (alojamiento, alimentación, transporte, compras, otros), estado y nota.

**Cómo leer el saldo:** positivo significa que el colaborador le debe a Libertat; negativo, que Libertat le debe al colaborador. Todo se calcula con fórmulas.

**Cifras al corte:**
- 102 anticipos por 61,4 M girados, de los cuales 45,7 M ya están legalizados.
- Saldo a favor de Libertat: 12,16 M, repartido en 19 personas. De eso, 10,8 M todavía no tiene soporte de gastos.
- Libertat no le debe nada a ningún colaborador.

**Cruce con Movimientos Consolidado:** los movimientos con TIPO "Anticipo" suman 66,6 M en 120 movimientos, frente a 61,4 M del control. Hay una diferencia de 5,2 M por explicar (¿anticipos de 2025, devoluciones o TIPO mal asignado?).

## Pestañas 12–14 — General, Nómina 2026 y Nómina 2027 (22-dic-2026)
- **General:** son notas sueltas de Sergio. No se revisa.
- **Nómina 2026 y 2027:** son simulaciones que hace Sergio para proyectar el costo de nómina. Las sobrepondera a propósito para que el análisis sea más conservador.
- **Hay dos versiones de "Nómina 2027" y no coinciden:**
  - En el libro 2026: 102,9 M/mes, con Valentina y Andrés en Growth.
  - En el libro 2027: 104,1 M/mes, con Santi y Natalia. **Esta es la que alimenta el PPTO 2027**: B56 = H22 × 1,12 en enero.
- **Cómo el PPTO 2027 arma la nómina mes a mes (caja):**
  - Enero: base × 1,12.
  - Febrero: se suman las cesantías de quienes ya estaban en nómina.
  - Junio y diciembre: base × 1,5, por las primas. Como se aplica también a los de prestación de servicios, ya es conservador.
  - Total del año: 1.403 M. La hoja calcula un "Total Costo" causado de 1.470 M.
- **Raúl en nómina 2027 (11,2 M):** como empleador, Libertat está obligada a aplicar los embargos que lleguen sobre su salario. Es un tema para su abogado y Fernando.
- **Observaciones para validar con Fernando:**
  - **Seguridad social (H21):** se calcula como el 15 % de los salarios de nómina. El piso es ~16,5 %: pensión 12 %, caja 4 % y ARL ~0,5 %. Si aplican salud del 8,5 % e ICBF/SENA del 5 %, por la Ley de Rescate o por no tener la exoneración, sube a ~30 %. Eso serían ~+12 M/mes.
  - **Aumentos:** se usa una inflación del 7 %. Si el decreto del salario mínimo 2027 sube más que eso, hay que ajustar los salarios cercanos al mínimo (asistente, Natalia) y el auxilio de transporte. **Pendiente: verificar la cifra oficial, no la conozco.**
  - **Reserva de liquidación 2027:** con ~80 M/mes de salarios de nómina en 2027, un mes de salarios son ~80 M.

## Pestañas 15–17 (22-dic-2026)
- **15 Info Adicional:** guarda información del Régimen SIMPLE (tarifas y demás). Es de referencia y no se revisa.
- **16 Presupuesto Clientes:** son bolsas prepagadas por clientes. Paula lleva aquí el control de cuánto se ha gastado de cada una.
  - **Vero bolsa 30M (Bancolombia):** quedan 0,39 M disponibles, prácticamente ejecutada.
  - **GACSD:** ejecutada.
  - **Fundación BI (USD, corte 16-dic):** se han ejecutado USD 7.649 y quedan USD 8.863 de 2026, el 54 % de la bolsa. A eso se suma la nueva bolsa de Chisec: 5.000 usuarios × USD 2,50. **Es un pasivo con el cliente (servicio por entregar).**
  - **MuRal, bolsa de incentivos:**
    - Desglose de la hoja: 120 M facturados − 15 % SIMPLE − 15 % fee = 84 M disponibles.
    - Gastado según la hoja: solo 1,1 M en bonos D1, con registro hasta septiembre.
    - **Está desactualizada:** según la FE 312, la bolsa de incentivos (80,7 M) se cerró en diciembre.
    - El SIMPLE se calcula al 15 %, más alto que la tarifa efectiva (~13 %). Es un criterio conservador.
- **17 CC y Activos Fijos:** muestra los centros de costo antiguos (columnas A–C) y un inventario de 57 activos por 41,4 M (columnas G–L).
  - **El último registro es del 15-may-2025.** Sergio confirma que nadie lo revisa y que está desactualizado.
  - **Faltan las compras de equipos de 2026** que aparecen en Movimientos Consolidado (TIPO "Equipo/s"):
    - PC de Luis David por 2,6 M (jun).
    - Mac de Sergio Alejandro por 5,0 M (nov–dic).
    - Disco duro de José Miguel por 1,0 M (sep).
  - Siguen como poseedores personas que ya no están en el equipo (Daniel Moreno, Alejandra Ballesteros, Karol Hurtado, Oscar Castro, Franky Cardona, Santiago Camargo, Verónica Tamayo).
  - El celular de Sergio (4,65 M, oct) se registró como Gasto Personal: está bien que no figure como activo de Libertat.
