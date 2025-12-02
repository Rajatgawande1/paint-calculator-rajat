import json
import time
import requests
import subprocess
import sys
import socket
import pytest
from pages.home_page import HomePage
from pages.dimensions_page import DimensionsPage
from pages.results_page import ResultsPage

BASE = "http://localhost:9200"


def test_api_positive_and_negative():
    # Positive case: single room
    payload = {
        "room-1": {"length": 10, "width": 10, "height": 8}
    }
    r = requests.post(f"{BASE}/api/v1/calculate", json=payload)
    assert r.status_code == 200
    data = r.json()

    # feet: ((10*2)+(10*2))*8 = (20+20)*8 = 40*8 = 320
    assert data["room-1"]["ft"] == 320
    # gallons: ceil(320/350) = 1
    assert data["room-1"]["gallons"] == 1

    # Negative values should be handled by server logic (coerce to ints and compute)
    payload_neg = {
        "room-1": {"length": -10, "width": 10, "height": 8}
    }
    r2 = requests.post(f"{BASE}/api/v1/calculate", json=payload_neg)
    assert r2.status_code == 200
    data2 = r2.json()
    # negative length becomes -10 and will compute perimeter accordingly; ensure numeric response
    assert isinstance(data2["room-1"]["ft"], int)


def _is_port_open(host: str, port: int) -> bool:
    try:
        with socket.create_connection((host, port), timeout=1):
            return True
    except OSError:
        return False


@pytest.fixture(scope="module", autouse=True)
def server_process():
    """Ensure the Flask server is running for tests in this module.

    Starts the server if nothing listens on 127.0.0.1:9200 and tears it down
    after the module tests complete.
    """
    proc = None
    if not _is_port_open('127.0.0.1', 9200):
        proc = subprocess.Popen([sys.executable, '-m', 'paint_calculator.run'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        timeout = time.time() + 15
        while time.time() < timeout:
            if _is_port_open('127.0.0.1', 9200):
                break
            time.sleep(0.2)

    try:
        yield
    finally:
        if proc:
            try:
                proc.terminate()
                proc.wait(timeout=3)
            except Exception:
                try:
                    proc.kill()
                except Exception:
                    pass


def test_ui_end_to_end(page):
    """End-to-end UI flow using pytest-playwright's `page` fixture.

    The test will start the Flask server as a subprocess only if nothing is
    listening on 127.0.0.1:9200, and will tear it down when finished.
    """
    server = None
    if not _is_port_open('127.0.0.1', 9200):
        server = subprocess.Popen([sys.executable, '-m', 'paint_calculator.run'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

        # wait for server to be available on port 9200
        timeout = time.time() + 15
        while time.time() < timeout:
            if _is_port_open('127.0.0.1', 9200):
                break
            time.sleep(0.2)

    try:
        # Use Page Objects for interactions
        home = HomePage(page)
        dims = DimensionsPage(page)
        results = ResultsPage(page)

        home.goto(BASE)
        home.enter_rooms(1)
        home.submit()

        # Wait for dimensions page to load and patch form action so client JS uses test fast-path
        page.wait_for_load_state('load')
        page.evaluate("() => { const f = document.querySelector('form[action=\"results\"]') || document.querySelector('form'); if (f) { f.action = f.action + '?test=true'; } }")

        # Enter dimensions and submit
        dims.set_room_dimensions(0, 10, 10, 8)
        dims.submit()

        # Wait for results page and allow the client JS to call the API
        page.wait_for_load_state('networkidle')
        # result-injector uses a short timeout in test mode; wait a bit
        page.wait_for_timeout(3000)

        # Use ResultsPage POM to interact with results
        results.open_modal()
        results.wait_for_table()
        texts = results.get_room_row_texts('room-1')

        assert texts[0] == '1'
        assert texts[1] == '320'
        assert texts[2] == '1'

        assert 'Total Gallons Required: 1' in results.total_gallons_text()
    finally:
        if server:
            try:
                server.terminate()
                server.wait(timeout=3)
            except Exception:
                try:
                    server.kill()
                except Exception:
                    pass


def test_missing_required_field(page):
    """Leave a required field empty on the Dimensions page and ensure the
    browser blocks submission (stays on the dimensions page).
    """
    home = HomePage(page)
    dims = DimensionsPage(page)

    home.goto(BASE)
    home.enter_rooms(1)
    home.submit()

    page.wait_for_load_state('load')
    # Patch form to use test fast-path (not necessary for this negative case,
    # but harmless)
    page.evaluate("() => { const f = document.querySelector('form[action=\"results\"]') || document.querySelector('form'); if (f) { f.action = f.action + '?test=true'; } }")

    # Fill length and width but leave height empty
    dims.set_room_dimensions(0, 10, 10, '')
    # Attempt to submit; HTML5 validation should block navigation to /results
    dims.submit()
    assert 'dimensions' in page.url


def test_zero_rooms_validation(page):
    """Try to submit 0 rooms from the home page; browser should enforce
    the `min=1` and prevent navigation to the dimensions page.
    """
    home = HomePage(page)
    home.goto(BASE)
    home.enter_rooms(0)
    home.submit()

    # The browser should prevent submission; ensure we did not navigate to dimensions
    assert 'dimensions' not in page.url
