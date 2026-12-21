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
