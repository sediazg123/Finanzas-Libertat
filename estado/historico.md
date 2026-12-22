# Histórico financiero de Libertat (2021–2025, con 2026 estimado)
Cifras en millones de COP.
- **EEFF:** estados financieros NIIF oficiales firmados por Fernando Cuéllar (SharePoint › `Estados Financieros Oficiales por año/`). 2021 sale de la columna comparativa del EEFF 2022.
- **Excel:** `Movimientos Historicos.xlsx`, procesado con `execution/historico.py`.

## Estado de resultados oficial (EEFF)
| | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|
| Ingresos por servicios | 401,2 | 540,1 | 1.432,6 | 2.348,7 (+6,3 otros) | 3.794,4 |
| Gastos de personal | — | — | — | 408,7 | 914,2 |
| Gastos de operación | 216,3 | 369,4 | 567,8 | 974,1 | 1.307,3 |
| **Utilidad operacional** | 184,9 | 170,7 | 864,8 | 972,1 | 1.572,9 |
| Margen operacional | 46 % | 32 % | 60 % | 41 % | 41 % |
| Ingresos financieros (Endowment) | 0,1 | 22,3 | 52,1 | 90,4 | 322,4 |
| Costos financieros | 2,7 | 7,7 | 42,4 | 10,8 | 72,7 |
| Impuesto de renta / SIMPLE | 33,5 | 41,1 | 87,6 | 47,8 | **761,5** |
| **Utilidad neta** | 148,8 | 144,3* | 786,9 | 1.003,9 | 1.061,1 |
| Margen neto | 37 % | 27 % | 55 % | 43 % | 28 % |

*En el EEFF 2023, la utilidad de 2022 aparece reexpresada en 142,3.

## Balance (31-dic)
| | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|
| Efectivo | 0,8 | 2,0 | 1,7 | 1,1 | 4,6 |
| Inversiones (Endowment + Fiducuenta) | 192,6 | 242,9 | 1.174,9 | 2.186,9 | 3.333,5 |
| Cuentas por cobrar | 0 | 11,4 | 0 | 12,1 | 96,6 |
| Activos totales | 254,5 | 360,0 | 1.215,0 | 2.280,8 | 3.503,4 |
| Pasivos por impuestos | 50,9 | 13,1 | 83,2 | 82,7 | 307,7 |
| Beneficios a empleados | — | — | — | 30,8 | 114,8 |
| **Patrimonio** | 203,6 | 346,8 | 1.131,7 | 2.135,7 | 3.046,8 |

En 2025 hubo una readquisición de acciones propias por 149,95; en el Excel aparece como TIPO "Readquisición".

## Cruce Excel (caja) contra EEFF (causación): ingresos
| Año | Excel "Ingreso" | EEFF | Diferencia | Lectura |
|---|---|---|---|---|
| 2021 | 401,2 | 401,2 | 0 | Cuadra |
| 2022 | 530,5 | 540,1 | −9,6 | Corte de año, que se revierte en 2023 |
| 2023 | 1.442,2 | 1.432,6 | +9,6 | Ídem. En el Excel, 1.213 aparece como TIPO "ANTICIPO" (CSC) |
| 2024 | 2.358,9 | 2.355,0 | +3,9 | Cuadra |
| 2025 | 3.683,0 | 3.794,4 | −111,4 | Facturado y no cobrado al cierre (CxC de 96,6) |

**Para Comparativos:** las ventas históricas que usa (401 / 531 / 1.345 / 2.358 / 3.645) vienen del Excel. Para medir márgenes oficiales conviene usar las del EEFF.

## Hallazgos para validar con Fernando
1. **Impuesto 2025 de 761,5 (20 % de los ingresos).** En 2024 fue de 47,8 (2 %) y en Comparativos se estima ~13 % para 2026. Hay que entender qué incluye: SIMPLE, renta, ajuste de años anteriores. Es el número que más movió la utilidad neta de 2025.
2. **Beneficios a empleados en 2025: 914** en EEFF, frente a "Nómina" de 1.022 en el Excel (incluye prestación de servicios y Gasto Personal en otras líneas). Las clasificaciones no coinciden 1 a 1.
3. **Activos fijos:** PP&E en el EEFF 2025 de 35,9, frente a un inventario de la pestaña 17 de 41,4 (costo histórico).
4. **Intangibles:** 32,8 sin cambio desde 2021. Hay que confirmar si se amortizan.

## Pendiente
- Las pestañas "2025 - Endowment" del histórico (rentabilidad por vehículo en 2025) todavía no están procesadas. Sirven para comparar con el Endowment de 2026.
- Clasificación de gastos por naturaleza del Excel 2020–2025 (nómina, materiales, tiquetes, software, etc.) para seguir tendencias de costo. Ya la genera `execution/historico.py`.
