from fastapi import FastAPI

app = FastAPI(title="Mnemosyne Processing Engine")

@app.get("/")
def read_root():
    return {"status": "Mnemosyne Engine is Online", "model": "pending"}