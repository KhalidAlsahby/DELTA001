from fastapi import FastAPI
from backend.config.settings import settings
from backend.routes.work_orders import router as work_order_router

app = FastAPI(title=settings.app_name)
app.include_router(work_order_router)


@app.get("/health")
def health():
    return {"status": "ok", "app": settings.app_name}
