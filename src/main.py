from fastapi import FastAPI
from config.settings import settings
from config.di import build_container
from agents.telegram.webhook import router as telegram_router
from application.usecases.poll_and_evaluate import poll_and_evaluate
import os
import signal
app = FastAPI(title="EasyAlerts")

@app.on_event("startup")
async def startup():
    app.state.di = build_container()

@app.on_event("shutdown")
async def shutingdown():
    print("Shutting down EasyAlerts...")

@app.post("/shutdown")
async def shutdown():
    # DEV ONLY: kills the current process
    os.kill(os.getpid(), signal.SIGINT)
    return {"ok": True, "message": "shutdown requested"}

@app.get("/health")
async def health():
    return {"ok": True}

@app.post("/jobs/poll")
async def job_poll():
    di = app.state.di
    symbols = [s.strip().upper() for s in settings.poll_symbols_default.split(",") if s.strip()]
    return await poll_and_evaluate(di.alerts_repo, di.market_data, di.notifier, symbols=symbols)

app.include_router(telegram_router)
