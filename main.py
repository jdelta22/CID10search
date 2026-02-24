from fastapi import FastAPI
from cid_acess import load_data

app = FastAPI()

@app.get("/subcat/{cid}")
def get_subcat(cid: str):
    data = load_data(cid)

    if data.empty:
        return {"error": "CID não encontrado"}

    return {"data": data.to_dict(orient="records")}