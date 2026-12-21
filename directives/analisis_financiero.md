# Directiva: Análisis financiero mensual y consolidado

## Objetivo
Convertir los movimientos bancarios que registra Paula en un estado de resultados mensual y acumulado de Libertat. Debe mostrar ventas, costo de ventas, gastos operacionales, impuestos, las distintas utilidades y el margen por cliente, sin tocar el libro original.

## Regla de oro
El libro `Resumen de Facturas 202X (Flujo de Caja).xlsx` es **solo lectura**. Todo resultado va a un archivo nuevo en `outputs/`.

Los datos financieros reales (`.xlsx`, `.csv`) **nunca se suben al repositorio**. Están bloqueados en `.gitignore`.

## Entradas
- Una copia del libro, guardada en `.tmp/input/`. Se obtiene de dos formas:
  - Subida al chat.
  - Desde SharePoint con `read_resource` agregando `?as=file` al URI.
- Las hojas que se leen están en `execution/catalogo.json → hojas_movimientos`. Hoy son Cuenta de Ahorros, Tarjeta de Credito Antigua y Tarjeta Credito Nueva.
- Columnas de esas hojas: FECHA, RUBRO, CENTRO DE COSTO, PROYECTO, TIPO, PROVEEDOR, CONCEPTO, VALOR TOTAL (negativo = sale), CUENTA.

## Herramienta
```
python -I execution/analisis_financiero.py .tmp/input/<libro>.xlsx [outputs/<salida>.xlsx]
```
El catálogo de normalización y clasificación está en `execution/catalogo.json`. Cuando aparezca una variante nueva de nombre o un centro de costo nuevo, se agrega ahí.

## Reglas de clasificación (base caja)
| Condición | Línea |
|---|---|
| PROYECTO o TIPO = "Tarjeta Credito" | Interno: pago de tarjeta. Sale de Ahorros y entra a la TC, así que neto debe dar 0 |
| RUBRO = Transferencias entre Cuentas | Traslados con Endowment / fondos. No es resultado, es financiación |
| RUBRO = Ingreso y CC = Administrativo | Otros ingresos (intereses de ahorros) |
| RUBRO = Ingreso, cualquier otro CC | **Ventas** (cliente = CC). El valor ya viene sin IVA |
| RUBRO = Impuestos y TIPO ∈ {ANTICIPO SIMPLE, ICA, GMF} o CC = GMF | **Impuestos** (costo real) |
| RUBRO = Impuestos y TIPO ∈ {IVA, Rete IVA, Retenciones, Rete Fuente} | **IVA y retenciones**. Son impuestos de paso: afectan la caja, no la utilidad |
| RUBRO = Gastos y CC ∈ {Nomina, Prestacion Servicios, Gasto Personal, Administrativo, Tech, Comercial, Certificaciones} | **Gastos operacionales** |
| RUBRO = Gastos y CC = Gasto Personal, TIPO = Reembolso | Reembolsos de Sergio a Libertat (línea aparte) |
| RUBRO = Gastos, cualquier otro CC (clientes y proyectos) | **Costo de ventas** (cliente = CC) |

Gasto Personal = salario de Sergio.

## Estructura del estado de resultados
1. Ventas − Costo de ventas = **Utilidad bruta**
2. − Gastos operacionales = **Utilidad operacional**
3. + Intereses − Impuestos (SIMPLE, ICA, GMF) = **Utilidad neta**
4. ± IVA y retenciones = **Flujo de caja operativo**
5. ± Traslados con Endowment ± pago de tarjeta (residuo) = **Variación de caja**

## Salida
`outputs/Analisis_Financiero_Libertat.xlsx`, con las hojas Resumen, Estado de resultados, Margen por cliente, Detalle gastos, Calidad de datos y Movimientos.

## Controles que corre el script
- **Cuadre con la caja:** la suma de todas las líneas debe dar la suma de los movimientos. Si no cuadra, el script se detiene (`assert`).
- **Pagos de tarjeta:** lo que sale de Ahorros contra lo que entra a la TC. Si no da cero, se reporta la diferencia.
- **Cuadre de Paula:** saldo según movimientos contra saldo según el banco, tomado de las filas "Saldo Movimientos".
- **Datos incompletos:** movimientos sin clasificar, sin centro de costo, sin tipo o sin proveedor.
- **Signos raros:** ingresos con valor negativo.
- **Variantes de nombre:** se listan las que se normalizaron.

## Validación hecha (2026-12-07)
- De enero a noviembre, el consolidado del script coincide peso a peso con la hoja "Movimientos Consolidado" de Sergio.
- Diciembre tenía una diferencia de 2 movimientos de TC del 4 de diciembre, que Sergio todavía no había consolidado.
- Resultado 2026 (al 4 de diciembre): ventas 1.837,6 M, utilidad operacional 200,8 M y utilidad neta −186,9 M.

## Pendientes por confirmar con Sergio
- **Reembolsos de Sergio:** entraron +170 M entre julio y octubre con concepto "INGRESO". ¿Son devolución de gastos personales o aporte de capital?
- **Prestación de servicios:** ¿es personal de proyectos? Si lo es, debería ir a costo de ventas.
- **Signo de intereses:** hay un abono de intereses negativo (−33.370 el 3 de agosto).
- **Lectura de enero:** incluye pagos de 2025 (IVA del 5.º bimestre, anticipo SIMPLE, nómina de diciembre). Como es base caja, no equivale a causación.
