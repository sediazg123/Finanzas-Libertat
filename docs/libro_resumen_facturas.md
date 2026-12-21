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
| L | NIVEL DE CONFIANZA | Alto / Medio. Existe desde el 2-dic-2026 (pendiente: confirmar quién la llena y con qué criterio) |
| M | OBSERVACIONES | Evidencia de la clasificación (correo, cuenta de cobro, comentario de Sergio) |

**Estructura especial:**
- **Fila 2:** saldo inicial del extracto al 31-dic del año anterior. No tiene RUBRO. El rótulo dice "SALDO FINAL 2024", pero es el de 2025.
- **Al final de la hoja:** bloque de cuadre "Cuentas | Saldo Movimientos | Saldo Cuenta SV". Compara `=SUM(H2:H…)` con el saldo de la Sucursal Virtual y debajo muestra la diferencia. No es un movimiento.
