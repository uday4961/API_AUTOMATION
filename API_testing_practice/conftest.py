import pytest
import logging
import os
from datetime import datetime
from data.Api_data import *
from base.api_base import APIBase

# Remove this global basicConfig to avoid conflicts
# logging.basicConfig(level=logging.INFO)

@pytest.fixture(scope="session")
def api_client():
    client = APIBase(BASE_URL)
    yield client
    client.close()

@pytest.fixture
def json_headers():
    from data.Api_data import JSON_HEADERS
    return JSON_HEADERS

@pytest.fixture(scope="session", autouse=True)
def setup_logging():
    """
    Configure logging for all tests.
    Logs are saved in 'logs/' folder with timestamped files.
    """
    # Create logs folder if it doesn't exist
    log_dir = "logs"
    os.makedirs(log_dir, exist_ok=True)

    # Timestamped log file for each test session
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    log_file = os.path.join(log_dir, f"test_run_{timestamp}.log")

    # Clear existing handlers if any (prevents conflicts)
    logger = logging.getLogger()
    if logger.hasHandlers():
        logger.handlers.clear()

    # Configure file handler for logging
    file_handler = logging.FileHandler(log_file, mode='a')
    formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
    file_handler.setFormatter(formatter)

    # Attach handler to root logger
    logger.setLevel(logging.INFO)
    logger.addHandler(file_handler)

    # Optional: also log to console
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    logging.info("==== Test Execution Started ====")
