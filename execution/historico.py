"""Normaliza 'Movimientos Historicos.xlsx' (2020-2025) a una tabla única y resume por año.

Uso: python execution/historico.py [ruta_xlsx] [salida_dir]
Salida: <salida>/historico_movimientos.pkl y resumen por año/rubro/tipo en pantalla.
Solo lectura sobre el libro original.
"""
import sys, pandas as pd

SRC = sys.argv[1] if len(sys.argv) > 1 else ".tmp/input/historicos.xlsx"
OUT = sys.argv[2] if len(sys.argv) > 2 else ".tmp"
COLS = ["FECHA", "RUBRO", "CENTRO DE COSTO", "PROYECTO", "TIPO", "PROVEEDOR", "CONCEPTO", "VALOR TOTAL"]

def norm(df, hoja):
    df = df.copy()
    df.columns = [str(c).strip().upper() for c in df.columns]
    df = df.loc[:, ~df.columns.duplicated()]
    if "PROYECTO" not in df:
        df["PROYECTO"] = df.get("CC FERNANDO")
    for c in COLS:
        if c not in df:
            df[c] = None
    df = df[COLS]
    df["FECHA"] = pd.to_datetime(df["FECHA"], errors="coerce")
    df["VALOR TOTAL"] = pd.to_numeric(df["VALOR TOTAL"], errors="coerce")
    df = df[df["FECHA"].notna() & df["VALOR TOTAL"].notna() & df["RUBRO"].notna()]
    for c in ["RUBRO", "CENTRO DE COSTO", "PROYECTO", "TIPO", "PROVEEDOR", "CONCEPTO"]:
        df[c] = df[c].astype(str).str.strip()
    df["HOJA"] = hoja
    return df

def cargar(src=SRC):
    xl = pd.ExcelFile(src)
    partes = []
    for h in xl.sheet_names:
        if "Endowment" in h:
            continue
        cuenta = "Tarjeta de Credito" if "Tarjeta" in h else "Cuenta de Ahorros"
        d = norm(xl.parse(h), h)
        d["CUENTA"] = cuenta
        partes.append(d)
    df = pd.concat(partes, ignore_index=True)
    df["AÑO"] = df["FECHA"].dt.year
    return df

if __name__ == "__main__":
    df = cargar()
    df.to_pickle(f"{OUT}/historico_movimientos.pkl")
    pd.set_option("display.width", 200)
    print(df.groupby(["AÑO", "HOJA"]).size())
    print((df.pivot_table(index="RUBRO", columns="AÑO", values="VALOR TOTAL", aggfunc="sum") / 1e6).round(1))
