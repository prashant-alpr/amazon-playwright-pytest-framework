import pytest
from playwright.sync_api import Playwright

@pytest.fixture(scope='session')
def browser(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto(url="https://amazon.in", wait_until="domcontentloaded")
    yield page
    context.close()
    browser.close()