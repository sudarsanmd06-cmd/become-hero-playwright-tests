# Become Hero — Playwright Test Suite (Python)

Smoke + regression automation suite for the **Become Hero** AI fitness web app  
Live app: https://celebrated-wisp-6f676c.netlify.app

Built as a personal project to gain hands-on Playwright automation experience  
alongside manual QA work, using Python + pytest-playwright.

---

## Project structure

```
become-hero-playwright-python/
├── pytest.ini               # Config: base URL, browsers, report path
├── requirements.txt         # Python dependencies
├── .gitignore
├── pages/
│   └── home_page.py         # Page Object Model (POM)
└── tests/
    ├── test_smoke.py        # 4 smoke tests
    └── test_regression.py   # 9 regression tests
```

---

## What is covered

| Area                        | Type       | File                   |
|-----------------------------|------------|------------------------|
| Page title + hero section   | Smoke      | test_smoke.py          |
| All 3 training tiers        | Smoke      | test_smoke.py          |
| BMI calculator fields       | Smoke      | test_smoke.py          |
| Ask Master chatbot widget   | Smoke      | test_smoke.py          |
| Tier selection (3 levels)   | Regression | test_regression.py     |
| BMI form → plan generation  | Regression | test_regression.py     |
| BMI form validation         | Regression | test_regression.py     |
| Set tracking / progress bar | Regression | test_regression.py     |
| Ask Master AI response      | Regression | test_regression.py     |
| FAQ accordion (2 items)     | Regression | test_regression.py     |

Cross-browser: **Chromium, Firefox, WebKit** (configured in pytest.ini)

---

## Setup

### 1. Install Python (3.8+)
Download from https://www.python.org/downloads/  
Verify: `python --version`

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Install Playwright browsers
```bash
playwright install
```

---

## Running tests

```bash
# Full suite (all browsers, smoke + regression)
pytest

# Smoke tests only
pytest tests/test_smoke.py

# Regression tests only
pytest tests/test_regression.py

# Single browser only (faster during development)
pytest --browser chromium

# Watch tests run in a real browser window
pytest --headed --browser chromium

# Stop after first failure
pytest -x
```

After any run, open `reports/report.html` in your browser to see the full HTML report.

---

## Key design decisions

**Page Object Model (POM)**  
All locators live in `pages/home_page.py`. Tests stay clean and readable.
If the app's HTML changes, you update locators in one place only.

**Role/placeholder-based locators**  
Uses `get_by_role()` and `get_by_placeholder()` — Playwright's recommended
approach. More resilient to CSS/class changes than CSS selectors.

**Click Start Training first**  
Important discovery during development: the tier selection, BMI calculator,
and workout plan sections are only rendered after clicking "Start Training →".
Tests that need those sections call `home.click_start_training()` first.
This is a real-world example of handling conditionally rendered content in SPAs.

**AI chatbot test**  
The Ask Master test has a 20-second timeout because it depends on the
Gemini API responding. Intermittent failures here are a valid QA
observation about AI-powered application reliability.

---

## What I learnt building this

- Setting up a Playwright Python project from scratch
- Writing a Page Object Model to organize locators
- Using `get_by_role`, `get_by_placeholder`, `expect`, `to_be_visible`
- Debugging locator failures using the Playwright HTML report
- Handling conditionally rendered content (SPA sections behind a CTA click)
- Cross-browser test configuration
- Parameterized tests with `@pytest.mark.parametrize`
- Writing a `.gitignore` and pushing to GitHub
