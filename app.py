from fastapi import FastAPI
from routes import contracts, disputes, notifications

app = FastAPI(title="AgentCourt API", version="1.0")

# Routers
app.include_router(contracts.router, prefix="/contracts", tags=["Contracts"])
app.include_router(disputes.router, prefix="/disputes", tags=["Disputes"])
app.include_router(notifications.router, prefix="/notifications", tags=["Notifications"])

@app.get("/")
def root():
    return {"message": "AgentCourt API Running 🚀"}
