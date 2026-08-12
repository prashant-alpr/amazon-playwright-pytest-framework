# Playwright-Pytest Amazon Automation Framework

[![Amazon E2E UI Tests](https://github.com/prashant-alpr/amazon-playwright-pytest-framework/actions/workflows/e2e-tests.yml/badge.svg)](https://github.com/prashant-alpr/amazon-playwright-pytest-framework/actions/workflows/e2e-tests.yml)
![Python 3.10](https://img.shields.io/badge/python-3.12.0-blue.svg)
![Playwright](https://img.shields.io/badge/playwright-v1.62.0-green.svg)

An enterprise-grade UI automation framework built with **Python, Pytest, and Playwright**, demonstrating advanced web automation patterns against a highly dynamic e-commerce platform (Amazon.in). 

## 🏗️ Architecture & Technical Highlights

This project is structured using a strict **Page Object Model (POM)** and showcases solutions to common complex automation challenges:

* **Dynamic Context Management:** Implements Playwright's `expect_page()` context managers to seamlessly intercept, capture, and switch execution states when Amazon forces search results into new browser tabs.
* **Resilient Synchronization:** Avoids hard-coded sleeps (`time.sleep`) entirely. Utilizes Playwright's auto-waiting mechanisms and DOM state evaluations (e.g., waiting for dynamic cart counters to update via injected JavaScript evaluation) for flaky-free execution.
* **Modular Configuration:** Browser initialization and teardown are decoupled using Pytest `conftest.py` fixtures with distinct session and function scopes.

## 🛠️ Tech Stack

* **Language:** Python 3.10+
* **Core Tool:** Playwright for Python
* **Test Runner:** Pytest

## 📂 Project Structure

```text
amazon_automation /
├── conftest.py                 # Core Playwright browser & context fixtures
├── data /
│   ├── cart_page_data.py       # Cart Page data
│   ├── home_page_data.py       # Home page data
├── locators /
│   ├── cart_page_locators.py   # Cart Page locators
│   ├── home_page_locators.py   # Home page locators
├── pages/
│   └── home_page.py            # Utilities and reusable methods
├── tests/
│   └── test_amazon_cart.py     # E2E test execution flow
├── results                     # Test Results html report
├── pytest.ini                  # Pytest execution command, markers and logging config
└── README.md
