# Paint Calculator — Test Plan and Automation

## Purpose
This document describes the test plan, automated tests that exist in this repository, how to run them, and recommendations for where tests should run (local, CI, nightly). It also documents problems encountered while writing tests and mitigations.

## Test Objectives
- Verify the paint calculation API returns correct values for valid inputs (positive tests).
- Verify the UI flow from entering rooms to viewing results works end-to-end (E2E).
- Validate form validation and error handling for missing or invalid inputs (negative tests).
- Provide fast, repeatable tests suitable for local development and stable CI execution.

## Test Types and Mapping
- Unit / API tests
  - Location: `tests/playwright_tests/test_paint_calculator.py::test_api_positive_and_negative`
  - Purpose: Fast validation of core calculation logic via the Flask API.
  - Execution time: Very fast (sub-second to a few seconds).
  - Suitable for: Local quick checks, CI pre-merge jobs.

- End-to-End (E2E) UI tests (Playwright + pytest)
  - Location: `tests/playwright_tests/test_paint_calculator.py::test_ui_end_to_end`
  - Purpose: Full browser-driven flow (enter rooms -> dimensions -> results modal) using the real front-end and back-end.
  - Execution time: ~10–20s (depends on environment).
  - Modes: headless (CI), headed (local interactive debugging)
  - Suitable for: CI integration tests, local debugging (headed)

- Negative UI tests
  - Location: `tests/playwright_tests/test_paint_calculator.py::test_missing_required_field`
  - Location: `tests/playwright_tests/test_paint_calculator.py::test_zero_rooms_validation`
  - Purpose: Ensure client-side/server-side validation works and errors are presented to users.
  - Execution time: small.
  - Suitable for: CI and local runs.

## Test Case Summary (high-level)
- Positive scenarios
  1. Single room, valid dimensions — verify calculated sq-ft and gallons (API + UI).
  2. Multiple rooms, valid dimensions — verify per-room and total gallons (API + UI).

- Negative scenarios
  1. Missing required field (height) — validation message shown and API rejects if submitted.
  2. Zero rooms — UI prevents proceeding or shows validation error.
  3. (Optional) Non-numeric inputs, extremely large values — good for extended regression.

## How to Run Tests Locally
Prereqs:
- Python 3.x and pip
- Repository checked out and working directory `paint-calculator-rajat`
- Playwright browsers installed once via `python -m playwright install`

Quick commands (PowerShell):

- Install package and dev dependencies:

```powershell
python -m pip install -e .
python -m pip install -r requirements-dev.txt
```

- Run API-only tests (fast):

```powershell
python -m pytest -q tests/playwright_tests/test_paint_calculator.py::test_api_positive_and_negative
```

- Run full UI E2E tests (headless, CI-like):

```powershell
python -m pytest -q --html=report.html --self-contained-html
```

- Run E2E tests in headed mode (interactive debugging):

```powershell
python -m pytest -q --headed --html=report.html --self-contained-html
```

- Run a single UI test (headed) for quick debugging:

```powershell
python -m pytest -q --headed tests/playwright_tests/test_paint_calculator.py::test_ui_end_to_end
```

## CI / Automation
- The repository includes `.github/workflows/ci.yml` which:
  - Installs Python and dev dependencies
  - Installs Playwright browsers
  - Starts the Flask server in the background
  - Runs `pytest` and generates `report.html` using `pytest-html`
  - Uploads `report.html` as an artifact named `pytest-report`

This workflow runs headless on GitHub Actions and is suitable for pull-request validation.
