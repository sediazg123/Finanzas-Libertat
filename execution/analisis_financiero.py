"""
Análisis financiero de Libertat a partir del libro "Resumen de Facturas" (solo lectura).

Uso:
    python -I execution/analisis_financiero.py <ruta_libro.xlsx> [ruta_salida.xlsx]

Qué hace:
 1. Lee las hojas de movimientos que llena Paula (Ahorros y Tarjetas) — nunca modifica el libro.
 2. Consolida, normaliza nombres (catalogo.json) y clasifica cada movimiento en una línea del
    estado de resultados.
 3. Genera un Excel NUEVO con: Resumen, Estado de resultados mensual, Margen por cliente,
    Detalle de gastos, Calidad de datos y Movimientos clasificados.
"""
import json
import sys
from pathlib import Path

import openpyxl
import pandas as pd
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

AQUI = Path(__file__).resolve().parent
CAT = json.loads((AQUI / "catalogo.json").read_text(encoding="utf-8"))
COLS = ["FECHA", "RUBRO", "CC", "PROYECTO", "TIPO", "PROVEEDOR", "CONCEPTO", "VALOR", "CUENTA"]
MESES = ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"]


# ---------------------------------------------------------------- 1. lectura
def leer_movimientos(libro: Path):
    wb = openpyxl.load_workbook(libro, read_only=True, data_only=True)
    frames, cuadres = [], []
    for hoja in CAT["hojas_movimientos"]:
        if hoja not in wb.sheetnames:
            print(f"AVISO: no existe la hoja '{hoja}'", file=sys.stderr)
            continue
        filas = list(wb[hoja].iter_rows(min_row=2, values_only=True))
        df = pd.DataFrame([list(f[:9]) + [None] * (9 - len(f[:9])) for f in filas], columns=COLS)
        df["HOJA"] = hoja
        df["FILA"] = range(2, 2 + len(df))
        # Cuadre de Paula: fila con "Saldo Movimientos" en el encabezado y valores debajo
        for i, f in enumerate(filas):
            if any(isinstance(v, str) and v.strip() == "Saldo Movimientos" for v in f) and i + 1 < len(filas):
                sig = filas[i + 1]
                if isinstance(sig[7], (int, float)) and isinstance(sig[8], (int, float)):
                    cuadres.append({"Hoja": hoja, "Saldo según movimientos": sig[7],
                                    "Saldo según banco (SV)": sig[8], "Diferencia": sig[7] - sig[8]})
        frames.append(df)
    df = pd.concat(frames, ignore_index=True)
    # OJO: pd.NaT es instancia de datetime -> usar notna(), no isinstance()
    df["FECHA"] = pd.to_datetime(df["FECHA"], errors="coerce")
    es_num = df["VALOR"].apply(lambda x: isinstance(x, (int, float)) and not isinstance(x, bool))
    rubro_ok = df["RUBRO"].apply(lambda x: isinstance(x, str) and x.strip() != "")
    saldos_iniciales = df[df["FECHA"].notna() & es_num & ~rubro_ok]
    mov = df[df["FECHA"].notna() & es_num & rubro_ok].copy()
    mov["VALOR"] = mov["VALOR"].astype(float)
    return mov, saldos_iniciales, pd.DataFrame(cuadres)


# ---------------------------------------------------------- 2. normalización
def normalizar(mov: pd.DataFrame):
    originales = mov[["CC", "TIPO"]].copy()
    for c in ["RUBRO", "CC", "PROYECTO", "TIPO", "PROVEEDOR", "CONCEPTO", "CUENTA"]:
        mov[c] = mov[c].apply(lambda x: " ".join(x.split()) if isinstance(x, str) else ("" if pd.isna(x) else str(x)))
    mov["CC"] = mov["CC"].replace(CAT["normalizar_cc"])
    mov["TIPO"] = mov["TIPO"].replace(CAT["normalizar_tipo"])
    cambios = []
    for col in ["CC", "TIPO"]:
        o = originales[col].astype(str)
        dif = o != mov[col]
        for (a, b), n in pd.DataFrame({"de": o[dif], "a": mov.loc[dif, col]}).value_counts().items():
            cambios.append({"Campo": col, "Valor original": repr(a), "Normalizado a": b, "Filas": n})
    return mov, pd.DataFrame(cambios)


# ------------------------------------------------------------ 3. clasificación
def clasificar(r):
    """Devuelve (bloque, línea, cliente)."""
    rubro, cc, tipo, proy = r.RUBRO, r.CC, r.TIPO, r.PROYECTO
    if proy == CAT["proyecto_pago_tarjeta"] or tipo == CAT["proyecto_pago_tarjeta"]:
        return "Interno", "Pago de tarjeta (Ahorros ↔ TC)", ""
    if rubro == "Transferencias entre Cuentas":
        return "Inversiones", "Traslados con Endowment / fondos", ""
    if rubro == "Ingreso":
        if cc == "Administrativo":
            return "Otros ingresos", "Intereses cuenta de ahorros", ""
        return "Ventas", "Ventas", cc
    if rubro == "Impuestos":
        if cc == "GMF" or tipo == "GMF":
            return "Impuestos", CAT["impuestos_costo"]["GMF"], ""
        if tipo in CAT["impuestos_costo"]:
            return "Impuestos", CAT["impuestos_costo"][tipo], ""
        if tipo in CAT["impuestos_paso"]:
            return "IVA y retenciones", CAT["impuestos_paso"][tipo], ""
        return "Impuestos", f"Otros impuestos ({tipo})", ""
    if rubro == "Gastos":
        if cc in CAT["cc_gastos_operacionales"]:
            linea = CAT["cc_gastos_operacionales"][cc]
            if cc == "Gasto Personal" and tipo == "Reembolso":
                linea = "Reembolsos de Sergio a Libertat"
            return "Gastos operacionales", linea, ""
        return "Costo de ventas", "Costo de ventas", cc
    return "Sin clasificar", f"Rubro desconocido: {rubro}", ""


# ------------------------------------------------------------- 4. reportes
ORDEN = [
    ("Ventas", None), ("Costo de ventas", None), ("=UB", "UTILIDAD BRUTA"),
    ("Gastos operacionales", "Nómina"), ("Gastos operacionales", "Prestación de servicios"),
    ("Gastos operacionales", "Salario Sergio (Gasto Personal)"),
    ("Gastos operacionales", "Reembolsos de Sergio a Libertat"),
    ("Gastos operacionales", "Administrativo"), ("Gastos operacionales", "Tech, equipos & licencias"),
    ("Gastos operacionales", "Comercial"), ("Gastos operacionales", "Certificaciones"),
    ("=GO", "Total gastos operacionales"), ("=UO", "UTILIDAD OPERACIONAL"),
    ("Otros ingresos", "Intereses cuenta de ahorros"),
    ("Impuestos", "Anticipo SIMPLE"), ("Impuestos", "ICA"), ("Impuestos", "GMF (4x1000)"),
    ("=IMP", "Total impuestos"), ("=UN", "UTILIDAD NETA"),
    ("IVA y retenciones", None), ("=FO", "FLUJO DE CAJA OPERATIVO"),
    ("Inversiones", "Traslados con Endowment / fondos"), ("Interno", "Pago de tarjeta (Ahorros ↔ TC)"),
    ("=VC", "VARIACIÓN DE CAJA (Ahorros + TC)"),
]


def estado_resultados(mov: pd.DataFrame) -> pd.DataFrame:
    mov["MES"] = mov["FECHA"].dt.month
    piv = mov.pivot_table(index=["BLOQUE", "LINEA"], columns="MES", values="VALOR", aggfunc="sum", fill_value=0)
    meses = sorted(mov["MES"].unique())
    piv = piv.reindex(columns=meses, fill_value=0)

    def s(bloque, linea=None):
        if bloque not in piv.index.get_level_values(0):
            return pd.Series(0.0, index=meses)
        b = piv.loc[bloque]
        return (b.loc[linea] if linea in b.index else pd.Series(0.0, index=meses)) if linea else b.sum()

    filas, tot = {}, {}
    tot["UB"] = s("Ventas") + s("Costo de ventas")
    tot["GO"] = s("Gastos operacionales")
    tot["UO"] = tot["UB"] + tot["GO"]
    tot["IMP"] = s("Impuestos")
    tot["UN"] = tot["UO"] + s("Otros ingresos") + tot["IMP"]
    tot["FO"] = tot["UN"] + s("IVA y retenciones")
    tot["VC"] = mov.groupby("MES")["VALOR"].sum().reindex(meses, fill_value=0)
    for bloque, linea in ORDEN:
        if bloque.startswith("="):
            filas[linea] = tot[bloque[1:]]
        elif linea is None:
            filas[bloque] = s(bloque)
        else:
            filas["   " + linea] = s(bloque, linea)
    if "IVA y retenciones" in piv.index.get_level_values(0):
        for l in piv.loc["IVA y retenciones"].index:
            filas["   · " + l] = s("IVA y retenciones", l)
    er = pd.DataFrame(filas).T
    er.columns = [MESES[m - 1] for m in meses]
    er["Total año"] = er.sum(axis=1)
    # ubicar el desglose de IVA justo debajo de "IVA y retenciones"
    idx = list(er.index)
    desg = [i for i in idx if i.startswith("   · ")]
    base = [i for i in idx if i not in desg]
    pos = base.index("IVA y retenciones") + 1
    er = er.loc[base[:pos] + desg + base[pos:]]
    # control: la suma de todo debe igualar la variación de caja
    sin_clasif = mov[mov.BLOQUE == "Sin clasificar"]["VALOR"].sum()
    control = er.loc["FLUJO DE CAJA OPERATIVO", "Total año"] + er.loc["   Traslados con Endowment / fondos", "Total año"] \
        + er.loc["   Pago de tarjeta (Ahorros ↔ TC)", "Total año"] + sin_clasif - er.loc["VARIACIÓN DE CAJA (Ahorros + TC)", "Total año"]
    assert abs(control) < 1, f"El estado de resultados no cuadra con la caja: {control}"
    return er


def margen_clientes(mov: pd.DataFrame) -> pd.DataFrame:
    v = mov[mov.BLOQUE == "Ventas"].groupby("CLIENTE")["VALOR"].sum()
    c = mov[mov.BLOQUE == "Costo de ventas"].groupby("CLIENTE")["VALOR"].sum()
    m = pd.DataFrame({"Ventas": v, "Costo de ventas": c}).fillna(0)
    m["Utilidad bruta"] = m["Ventas"] + m["Costo de ventas"]
    m["Margen bruto %"] = m.apply(lambda r: r["Utilidad bruta"] / r["Ventas"] if r["Ventas"] else None, axis=1)
    m["% de las ventas"] = m["Ventas"] / m["Ventas"].sum()
    return m.sort_values("Ventas", ascending=False)


def calidad(mov):
    out = []
    tc = mov[mov.LINEA == "Pago de tarjeta (Ahorros ↔ TC)"].groupby("HOJA")["VALOR"].sum()
    out.append(("Pagos de tarjeta: lo que sale de Ahorros vs lo que entra a TC (debería sumar 0)",
                round(tc.sum(), 2), "; ".join(f"{k}: {v:,.0f}" for k, v in tc.items())))
    sc = mov[mov.BLOQUE == "Sin clasificar"]
    out.append(("Movimientos sin clasificar", len(sc), round(sc.VALOR.sum(), 2)))
    vac = mov[(mov.CC == "") | (mov.TIPO == "")]
    out.append(("Movimientos con Centro de costo o Tipo vacío", len(vac), round(vac.VALOR.sum(), 2)))
    sp = mov[(mov.PROVEEDOR == "")]
    out.append(("Movimientos sin proveedor", len(sp), round(sp.VALOR.sum(), 2)))
    neg_ing = mov[(mov.RUBRO == "Ingreso") & (mov.VALOR < 0)]
    out.append(("Ingresos con valor negativo (revisar signo)", len(neg_ing),
                "; ".join(f"{r.FECHA:%Y-%m-%d} {r.CONCEPTO} {r.VALOR:,.0f}" for r in neg_ing.itertuples())))
    return pd.DataFrame(out, columns=["Chequeo", "Resultado", "Detalle"])


# ------------------------------------------------------------- 5. Excel
AZUL = "1F3864"
F_TIT = Font(bold=True, size=14, color=AZUL)
F_HEAD = Font(bold=True, color="FFFFFF")
FILL_HEAD = PatternFill("solid", fgColor=AZUL)
FILL_TOT = PatternFill("solid", fgColor="DDE4EE")
NUM = '#,##0;[Red]-#,##0'
PCT = '0.0%;[Red]-0.0%'


def escribir_tabla(ws, df, fila0, col0=1, index_name="", formatos=None, totales=()):
    formatos = formatos or {}
    cols = [index_name] + list(df.columns)
    for j, c in enumerate(cols):
        cel = ws.cell(row=fila0, column=col0 + j, value=c)
        cel.font, cel.fill, cel.alignment = F_HEAD, FILL_HEAD, Alignment(horizontal="center", wrap_text=True)
    for i, (idx, fila) in enumerate(df.iterrows(), start=1):
        ws.cell(row=fila0 + i, column=col0, value=idx)
        for j, c in enumerate(df.columns, start=1):
            v = fila[c]
            v = None if (isinstance(v, float) and pd.isna(v)) else v
            cel = ws.cell(row=fila0 + i, column=col0 + j, value=v)
            cel.number_format = formatos.get(c, NUM)
        if idx in totales:
            for j in range(len(cols)):
                ws.cell(row=fila0 + i, column=col0 + j).font = Font(bold=True)
                ws.cell(row=fila0 + i, column=col0 + j).fill = FILL_TOT
    return fila0 + len(df) + 1


def generar_excel(salida, er, mc, mov, cal, cambios, cuadres, fuente):
    wb = openpyxl.Workbook()
    totales = {"Ventas", "UTILIDAD BRUTA", "Total gastos operacionales", "UTILIDAD OPERACIONAL",
               "Total impuestos", "UTILIDAD NETA", "FLUJO DE CAJA OPERATIVO", "VARIACIÓN DE CAJA (Ahorros + TC)"}

    # Resumen
    ws = wb.active
    ws.title = "Resumen"
    ws["A1"], ws["A1"].font = "Libertat — Análisis financiero", F_TIT
    ws["A2"] = f"Fuente (solo lectura): {fuente}. Corte: {mov.FECHA.max():%d-%b-%Y}. Base caja (movimientos bancarios)."
    ws["A3"] = "Generado por execution/analisis_financiero.py — no editar a mano; regenerar desde el script."
    k = er["Total año"]
    v = k["Ventas"]
    datos = [
        ("Ventas", v, 1), ("Costo de ventas", k["Costo de ventas"], k["Costo de ventas"] / v),
        ("Utilidad bruta", k["UTILIDAD BRUTA"], k["UTILIDAD BRUTA"] / v),
        ("Gastos operacionales", k["Total gastos operacionales"], k["Total gastos operacionales"] / v),
        ("Utilidad operacional", k["UTILIDAD OPERACIONAL"], k["UTILIDAD OPERACIONAL"] / v),
        ("Impuestos (SIMPLE, ICA, GMF)", k["Total impuestos"], k["Total impuestos"] / v),
        ("Utilidad neta", k["UTILIDAD NETA"], k["UTILIDAD NETA"] / v),
        ("IVA y retenciones (neto caja)", k["IVA y retenciones"], k["IVA y retenciones"] / v),
        ("Flujo de caja operativo", k["FLUJO DE CAJA OPERATIVO"], k["FLUJO DE CAJA OPERATIVO"] / v),
        ("Traslados desde Endowment", k["   Traslados con Endowment / fondos"], None),
    ]
    r = escribir_tabla(ws, pd.DataFrame(datos, columns=["", "Acumulado año", "% de ventas"]).set_index(""),
                       5, formatos={"% de ventas": PCT},
                       totales={"Utilidad bruta", "Utilidad operacional", "Utilidad neta", "Flujo de caja operativo"})
    ws.cell(row=r + 1, column=1, value="Cuadre de Paula (saldo movimientos vs banco)").font = Font(bold=True)
    if len(cuadres):
        escribir_tabla(ws, cuadres.set_index("Hoja"), r + 2)
    ws.column_dimensions["A"].width = 42
    for c in "BCDE":
        ws.column_dimensions[c].width = 20

    # Estado de resultados
    ws = wb.create_sheet("Estado de resultados")
    ws["A1"], ws["A1"].font = "Estado de resultados mensual (base caja, COP)", F_TIT
    ws["A2"] = "Valores negativos = salidas de dinero. El último mes puede ser parcial."
    escribir_tabla(ws, er, 4, totales=totales)
    pct = er.loc[["UTILIDAD BRUTA", "UTILIDAD OPERACIONAL", "UTILIDAD NETA"]].div(er.loc["Ventas"].replace(0, pd.NA))
    pct.index = ["Margen bruto %", "Margen operacional %", "Margen neto %"]
    escribir_tabla(ws, pct.astype(float), 6 + len(er), formatos={c: PCT for c in pct.columns})
    ws.column_dimensions["A"].width = 40
    for j in range(2, er.shape[1] + 2):
        ws.column_dimensions[get_column_letter(j)].width = 15
    ws.freeze_panes = "B5"

    # Margen por cliente
    ws = wb.create_sheet("Margen por cliente")
    ws["A1"], ws["A1"].font = "Ventas, costo directo y margen bruto por cliente (acumulado)", F_TIT
    escribir_tabla(ws, mc, 3, index_name="Cliente / Centro de costo",
                   formatos={"Margen bruto %": PCT, "% de las ventas": PCT})
    ws.column_dimensions["A"].width = 32
    for c in "BCDEF":
        ws.column_dimensions[c].width = 18

    # Gastos operacionales detalle por tipo
    ws = wb.create_sheet("Detalle gastos")
    ws["A1"], ws["A1"].font = "Gastos operacionales por centro de costo y tipo (acumulado)", F_TIT
    g = mov[mov.BLOQUE == "Gastos operacionales"].groupby(["LINEA", "TIPO"])["VALOR"].agg(["count", "sum"])
    g = g.reset_index().sort_values(["LINEA", "sum"])
    g["Etiqueta"] = g["LINEA"] + " · " + g["TIPO"]
    escribir_tabla(ws, g.set_index("Etiqueta")[["count", "sum"]].rename(columns={"count": "Movimientos", "sum": "Valor"}), 3,
                   formatos={"Movimientos": "0"})
    ws.column_dimensions["A"].width = 60
    ws.column_dimensions["B"].width = 14
    ws.column_dimensions["C"].width = 18

    # Calidad de datos
    ws = wb.create_sheet("Calidad de datos")
    ws["A1"], ws["A1"].font = "Chequeos automáticos", F_TIT
    r = escribir_tabla(ws, cal.set_index("Chequeo"), 3, formatos={"Resultado": "#,##0.##"})
    ws.cell(row=r + 1, column=1, value="Nombres normalizados (variantes encontradas)").font = Font(bold=True)
    if len(cambios):
        escribir_tabla(ws, cambios.set_index("Campo"), r + 2, formatos={"Filas": "0"})
    ws.column_dimensions["A"].width = 70
    ws.column_dimensions["B"].width = 30
    ws.column_dimensions["C"].width = 60

    # Movimientos clasificados
    ws = wb.create_sheet("Movimientos")
    m = mov[["FECHA", "HOJA", "FILA", "RUBRO", "CC", "PROYECTO", "TIPO", "PROVEEDOR", "CONCEPTO", "VALOR",
             "BLOQUE", "LINEA", "CLIENTE"]].sort_values(["FECHA", "HOJA", "FILA"])
    ws.append(list(m.columns))
    for c in ws[1]:
        c.font, c.fill = F_HEAD, FILL_HEAD
    for fila in m.itertuples(index=False):
        ws.append([fila[0].to_pydatetime()] + list(fila[1:]))
    for c in ws["A"][1:]:
        c.number_format = "yyyy-mm-dd"
    for c in ws["J"][1:]:
        c.number_format = NUM
    ws.auto_filter.ref = ws.dimensions
    ws.freeze_panes = "A2"
    for col, w in zip("ABCDEFGHIJKLM", [11, 24, 6, 12, 24, 24, 18, 28, 40, 15, 20, 32, 22]):
        ws.column_dimensions[col].width = w

    wb.save(salida)


# ----------------------------------------------------------------- main
def main():
    libro = Path(sys.argv[1])
    salida = Path(sys.argv[2]) if len(sys.argv) > 2 else AQUI.parent / "outputs" / "Analisis_Financiero_Libertat.xlsx"
    mov, saldos_ini, cuadres = leer_movimientos(libro)
    mov, cambios = normalizar(mov)
    mov[["BLOQUE", "LINEA", "CLIENTE"]] = mov.apply(clasificar, axis=1, result_type="expand")
    er = estado_resultados(mov)
    mc = margen_clientes(mov)
    cal = calidad(mov)
    salida.parent.mkdir(parents=True, exist_ok=True)
    generar_excel(salida, er, mc, mov, cal, cambios, cuadres, libro.name)
    tmp = AQUI.parent / ".tmp"
    tmp.mkdir(exist_ok=True)
    mov.to_pickle(tmp / "movimientos_clasificados.pkl")
    pd.set_option("display.width", 250)
    pd.set_option("display.max_columns", 20)
    print(f"Movimientos: {len(mov)} | {mov.FECHA.min():%Y-%m-%d} a {mov.FECHA.max():%Y-%m-%d}")
    print((er / 1e6).round(1).to_string())
    print("\nMargen por cliente (M COP)")
    print(mc.assign(**{c: mc[c] / 1e6 for c in ["Ventas", "Costo de ventas", "Utilidad bruta"]}).round(2).to_string())
    print("\nCalidad:\n", cal.to_string())
    print("\nCuadres:\n", cuadres.to_string())
    print(f"\nSalida: {salida}")


if __name__ == "__main__":
    main()
