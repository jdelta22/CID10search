import pandas as pd

# Carrega uma vez só quando o servidor sobe
df_subcat = pd.read_csv(
    "CID-10-SUBCATEGORIAS.CSV",
    sep=";",
    encoding="latin1"
)

# Padroniza
df_subcat["SUBCAT"] = (
    df_subcat["SUBCAT"]
    .str.replace(".", "", regex=False)
    .str.strip()
    .str.upper()
)

def load_data(cid: str):
    cid = cid.replace(".", "").upper()
    return df_subcat[df_subcat["SUBCAT"] == cid].fillna("")