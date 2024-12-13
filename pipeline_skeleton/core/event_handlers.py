"""
Methods that are called during API server startup and shutdown.
During startup, you can load the model and start a database connection (depening on your needs)
"""

from typing import Callable

from fastapi import FastAPI
from loguru import logger

from core.config import DEFAULT_MODEL_PATH
from pipeline_skeleton.core.ai_model.model import ModelClass


def _startup_model(app: FastAPI) -> None:
    # load model during startup.
    model_path = DEFAULT_MODEL_PATH
    model_instance = ModelClass(model_path)
    app.state.model = model_instance

def _startup_database(app: FastAPI) -> None:
    """start a database connection"""
    pass


def _shutdown_model(app: FastAPI) -> None:
    app.state.model = None


def start_app_handler(app: FastAPI) -> Callable:
    def startup() -> None:
        logger.info("Running app start handler.")
        _startup_model(app)

    return startup


def stop_app_handler(app: FastAPI) -> Callable:
    def shutdown() -> None:
        logger.info("Running app shutdown handler.")
        _shutdown_model(app)

    return shutdown