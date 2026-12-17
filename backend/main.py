from fastapi import FastAPI

app = FastAPI(title="DocuFlow AI API")


@app.get("/")
def root():
    return {"status": "ok", "project": "DocuFlow AI (SRP)"}