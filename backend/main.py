from fastapi import FastAPI
import uvicorn
import logging
import config

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import router as api_router
import argparse

logging.basicConfig(level=logging.DEBUG)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router)


if __name__ == "__main__":
    port = config.PORT
    print(f"Serving on http://0.0.0.0:{port}/")
    uvicorn.run(app, host="0.0.0.0", port=port)