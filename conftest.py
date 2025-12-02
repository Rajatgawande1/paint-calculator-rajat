import os
import datetime

from pytest_html import extras


def pytest_configure(config):
    """Create reports directory before tests run and store its path on the config."""
    reports_dir = os.path.join(str(config.rootdir), "reports")
    os.makedirs(os.path.join(reports_dir, "screenshots"), exist_ok=True)
    config.reports_dir = reports_dir


def pytest_unconfigure(config):
    # placeholder if we need cleanup later
    pass


import pytest


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Capture a screenshot with Playwright `page` fixture on test failure.

    Uses the `hookwrapper` pattern: yield to let pytest produce the report,
    then inspect the report and attach an image extra when available.
    """
    outcome = yield
    rep = outcome.get_result()

    try:
        if rep.when == "call" and rep.failed:
            page = item.funcargs.get("page", None)
            if page:
                ts = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
                safe_name = item.name.replace(" ", "_")
                fname = os.path.join(item.config.reports_dir, "screenshots", f"{safe_name}-{ts}.png")
                try:
                    page.screenshot(path=fname)
                except Exception:
                    pass

                extra = getattr(rep, "extra", [])
                extra.append(extras.image(fname))
                rep.extra = extra
    except Exception:
        pass
