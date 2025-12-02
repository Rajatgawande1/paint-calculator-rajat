## Synopsis

The **Paint Calculator** is a hypothetical project that calculates how many gallons of paint would be required to paint a number of rooms.

## Requirements

* Python 3
* Pip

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
