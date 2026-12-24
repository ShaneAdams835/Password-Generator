
import os
import sys
import threading

import pytest
from werkzeug.serving import make_server

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, PROJECT_ROOT)

from app import app


@pytest.fixture(scope="module")
def live_server():
    server = make_server("127.0.0.1", 5001, app)

    server_thread = threading.Thread(
        target=server.serve_forever
    )

    server_thread.start()

    yield "http://127.0.0.1:5001"

    server.shutdown()
    server_thread.join()


from selenium import webdriver


@pytest.fixture
def driver():
    browser = webdriver.Chrome()

    yield browser

    browser.quit()
