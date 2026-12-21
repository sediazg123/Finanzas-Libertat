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
