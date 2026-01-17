import uvicorn
from fastapi import FastAPI

from src.conn.database import Base, engine
from src.setup.logger import setup_logging
from src.routers.address import router as address_router

setup_logging()
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Address Book API")
app.include_router(address_router)


if __name__ == "__main__":
    uvicorn.run(
        "src.main:app",
        host="127.0.0.1",
        port=5000,
        reload=True,
    )
