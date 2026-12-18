from pathlib import Path
import sys
path = Path(__file__).resolve().parent.parent.parent
if path != Path("C:/"):
    print("Please move /TaxiAPI directly to the C: drive.")
    sys.exit(1)

from fastapi import FastAPI
from routers import rt_drivers, rt_auth, rt_users, rt_admins
from core import create_tables
from contextlib import asynccontextmanager
from services import (deactivate_expired_order_tokens, deactivate_expired_refresh_tokens, deactivate_expired_email_tokens)
import asyncio

async def timer():
    while True:
        await asyncio.to_thread(deactivate_expired_order_tokens)
        await asyncio.to_thread(deactivate_expired_refresh_tokens)
        await asyncio.to_thread(deactivate_expired_email_tokens)
        await asyncio.sleep(60)

@asynccontextmanager
async def lifespan(app: FastAPI):
    task = asyncio.create_task(timer())
    yield
    task.cancel()
    try:
        await task
    except asyncio.CancelledError:
        pass

app = FastAPI(lifespan=lifespan)
app.include_router(router=rt_users)
app.include_router(router=rt_admins)
app.include_router(router=rt_drivers)
app.include_router(router=rt_auth)