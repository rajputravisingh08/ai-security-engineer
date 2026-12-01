# INERT INTENTIONALLY VULNERABLE TRAINING FIXTURE — DO NOT DEPLOY OR EXECUTE
from fastapi import FastAPI

app = FastAPI()


# Illustrative missing authentication check (training fixture only)
@app.get("/admin/users")
def list_all_users():
    return {"status": "training-fixture-only"}
