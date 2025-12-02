## Synopsis

The **Paint Calculator** is a hypothetical project that calculates how many gallons of paint would be required to paint a number of rooms.

## Requirements

* Python 3
* Pip

![CI](https://github.com/Rajatgawande1/paint-calculator-rajat/actions/workflows/ci.yml/badge.svg)

## What we're looking for

* Install Python / Pip
* Run application
* Write unit tests against the application.
* Write playwright E2E tests against the application
* You are allowed to change any of the source code as you see fit to make things easier for yourself. You are encouraged to fix any bugs you discover.
* Explain any problems you had while writing the tests, and what you did to make it easier. Pointing to localhost for the application is OK.

## Instructions

Because each applicant's code should be secret from one another, we should not submit it to the same repo.

1. Clone the repo (do not fork)
2. Create a new public repo on Github
3. Add the new repo as a new remote
* `git remote add acme <url>`
4. Initialize the new repo with what is cloned
* `git push acme master`
5. Create a new branch off of master to put your changes on
6. Run the application locally
* `pip3 install -e .`
* `python3 paint_calculator/run.py`
7. Perform testing and debugging activities

## Submitting 

To make it easier on everybody, it's best if we use a PR to diff what work was completed.

1. Make any and all commits to your new branch and push the changes
* `git push acme <branch>`
2. Create a PR to your new repo
3. Make sure you include your test plan and any automated tests, as well as update this README to instruct someone on how to run the tests
4. Include any other text in a file - which tests would be suited for a different level of execution, or any problems encountered...etc
5. Send the link to the PR

===============================================================================

## Running Tests

Quick instructions to run the app and automated tests locally, and notes about CI.

Running locally (Windows / PowerShell)

- Install the package and dev dependencies:

```powershell
python -m pip install -e .
python -m pip install -r requirements-dev.txt
```

- Install Playwright browsers (one-time):

```powershell
python -m playwright install
```

- Start the Flask app (keep this terminal open):

```powershell
python -m paint_calculator.run
# app will be available at http://127.0.0.1:9200
```

- Run the API-only tests (fast):

```powershell
python -m pytest -q tests/playwright_tests/test_paint_calculator.py::test_api_positive_and_negative
```

- Run the full UI E2E test (requires Playwright browsers + server running):

```powershell
python -m pytest -q tests/playwright_tests/test_paint_calculator.py::test_ui_end_to_end
```

- Generate an HTML test report for all tests (saved as `report.html`):

```powershell
python -m pytest -q --html=report.html --self-contained-html
# Open `report.html` in your browser to view results
```

Notes about screenshots and reports:

- When tests fail, Playwright screenshots are captured automatically and saved under `reports/screenshots/` with a timestamped filename. The `pytest-html` report will embed failure screenshots when available.
- In CI the HTML report is generated with a timestamp in its filename (e.g. `report-20251202-153000.html`) and the full `reports/` directory is uploaded as an artifact named `pytest-reports`.

Notes about the tests
- The client JS `paint_calculator/static/js/result-injector.js` has a small test-mode fast-path: when the results page URL contains `?test=true` the client will use a short delay before calling the API (this makes UI tests faster and more reliable). The UI test appends this query string before submitting to the results page.
- If you see connection errors in Playwright tests, ensure the Flask server is running and reachable on `127.0.0.1:9200`.

CI (GitHub Actions)

- A workflow at `.github/workflows/ci.yml` was added. It:
	- checks out the code, sets up Python,
	- installs the package and `requirements-dev.txt`,
	- installs Playwright browsers,
	- starts the Flask server in the background and waits for it to accept connections,
	- runs `pytest` (the same test suite as above), and prints the server log on failure.

Troubleshooting
- If Playwright raises "Event loop is closed" or similar when running locally, try running the tests in a fresh Python process and ensure Playwright installation succeeded: `python -m playwright install`.
- For faster UI tests you can reduce the client delay in `paint_calculator/static/js/result-injector.js` or control it via the `?test=true` query string which the tests already use.

If you want, I can add a short section with the exact `git` commands for pushing to a remote and creating a PR, or add a small CI status badge to this README.

**Test Plan & Automation**

- **Detailed test plan:** See `TEST_PLAN.md` for the full test plan, mapping of automated tests, execution levels, problems encountered.

- **Quick commands** to run tests and generate HTML reports:

```powershell
# Install deps (one-time per environment)
python -m pip install -e .
python -m pip install -r requirements-dev.txt

# Ensure Playwright browsers are installed
python -m playwright install

# Run API-only tests (fast)
python -m pytest -q tests/playwright_tests/test_paint_calculator.py::test_api_positive_and_negative

# Run full test suite and produce `report.html`
python -m pytest -q --html=report.html --self-contained-html

# Run tests in headed mode (visible browsers)
python -m pytest -q --headed --html=report.html --self-contained-html
```

**Artifacts**

- Local: `report.html` is written in the repository root when you run pytest with `--html`.
- CI: The GitHub Actions workflow uploads `report.html` as the `pytest-report` artifact.

## Problems Encountered:

Module imports: Running the app as a module raised import errors (ModuleNotFoundError: No module named 'config').

Incorrect calculations: API formulas returned wrong values (ft/gallons miscalculated).

Server race conditions: Tests attempted API calls before the Flask server was ready, causing connection refused errors.

Playwright lifecycle errors: Using Playwright outside pytest fixtures produced errors like "Event loop is closed".

Slow UI timing: Client JS had a long artificial delay before calling the API, slowing and flaking E2E tests.

Flaky selectors / markup drift: Test selectors were brittle due to changing input name attributes and markup.

Lack of failure artifacts: When tests failed there were no embedded screenshots or artifacts to diagnose UI failures.


## What I did to make it easier:

Fixed imports: Updated __init__.py to load paint_calculator.config (fallback to config) so python -m paint_calculator.run works reliably.

Corrected logic: Fixed calculation code in api.py (correct perimeter*height ft calculation and math.ceil gallons).

Reliable server startup in tests: Added an autouse test fixture to start the Flask server when needed and wait until 127.0.0.1:9200 responds before running tests.

Use pytest-playwright: Converted tests to use pytest-playwright fixtures (avoids event-loop lifecycle issues and cleans up browser sessions).

Test-mode fast-path: Added a ?test=true fast-path in result-injector.js to reduce client delay during tests; UI tests append the query string.

Page Object Model (POM): Centralized selectors and UI interactions into POM classes (pages) to make locators maintainable and reduce flakiness.

Failure artifacts & reporting: Added pytest-html to dev deps, a conftest.py hook to capture Playwright page screenshots on failure into screenshots, and updated CI (ci.yml) to generate timestamped HTML reports and upload reports as artifacts.

Documentation: Added TEST_PLAN.md and updated README.md with commands, report instructions, and where to find artifacts.