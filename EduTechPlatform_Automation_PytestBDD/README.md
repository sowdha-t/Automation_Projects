# 🎓 EduTech Automation Framework – Selenium + Pytest-BDD

An end-to-end UI test automation framework for the EdTech platform [guvi.in](https://www.guvi.in), built with **Python, Selenium WebDriver and pytest-bdd**. It follows the **Page Object Model (POM)**, uses **Gherkin feature files** for readable test scenarios, and generates **Allure reports**.

---

## 📌 Highlights

- **BDD with Gherkin** – scenarios written in plain English (`.feature` files) and mapped to Python step definitions
- **Page Object Model** – locators and page actions separated from test logic
- **Data-driven testing** – invalid login cases read from a CSV file through `Scenario Outline`
- **Cross-browser** – Chrome, Firefox, Edge and Safari via a `--browser` option, plus `--headless` mode
- **Config management** – non-secret settings in `config.ini`, credentials in `.env`
- **Reusable utilities** – config reader, CSV reader, logger and common wait helpers
- **Reporting** – Allure reports with a screenshot attached automatically on failure
- **CI ready** – declarative `Jenkinsfile`

---

## 🧰 Tech Stack

| Area | Tool |
|---|---|
| Language | Python 3 |
| Browser automation | Selenium WebDriver |
| Test runner | pytest |
| BDD | pytest-bdd |
| Reporting | allure-pytest |
| Config / secrets | configparser (`config.ini`), python-dotenv (`.env`) |
| CI/CD | Jenkins (declarative pipeline) |

---

## ✅ Test Coverage (10 scenarios)

| # | Feature | Scenario |
|---|---|---|
| TC01 | Home page | Application URL loads without errors |
| TC02 | Home page | Page title is correct |
| TC03 | Home page | Login button is visible and navigates to the login page |
| TC04 | Home page | Sign Up button is visible and clickable |
| TC05 | Home page | Sign Up navigates to the register page |
| TC06 | Login | Login with valid credentials |
| TC07 | Login | Login with invalid credentials (data-driven from CSV: wrong email, wrong password, malformed email, empty fields) |
| TC08 | Dashboard | Main menu items are displayed |
| TC09 | Dashboard | Dobby GUVI Assistant is present |
| TC10 | Dashboard | Logout redirects the user out of the dashboard |

Both **positive** and **negative** scenarios are covered.

---

## 📂 Project Structure

```
EduTechPlatform_Automation-PytestBDD/
├── features/                  # Gherkin feature files
│   ├── home_page.feature
│   ├── login_page.feature
│   └── dashboard_page.feature
├── pages/                     # Page Object Model classes
│   ├── base_page.py
│   ├── home_page.py
│   ├── login_page.py
│   └── dashboard_page.py
├── step_definitions/          # Step implementations (glue code)
│   ├── test_home_page_steps.py
│   ├── test_login_page_steps.py
│   └── test_dashboard_page_steps.py
├── utils/                     # Reusable helpers
│   ├── config_reader.py
│   ├── csv_reader.py
├── data/
│   └── invalid_login_data.csv # Data for TC07
├── config/
│   └── config.ini             # URLs, timeout, default browser
├── conftest.py                # Fixtures: driver, page objects, config, credentials
├── pytest.ini
├── requirements.txt
├── Jenkinsfile
├── .env.example               # Template for credentials (real .env is git-ignored)
└── README.md
```

**How the layers fit together:** feature files describe *what* is tested, step definitions describe *when*, page objects describe *how*, and utils are the shared toolbox.

---

## ⚙️ Setup

```bash
# 1. Clone the repository
git clone <your-repo-url>
cd EdutechPlatform_Automation_PytestBDD

# 2. Create and activate a virtual environment
python -m venv .venv
.venv\Scripts\activate          # Windows
source .venv/bin/activate       # macOS / Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Add your credentials
cp .env.example .env           # then fill in GUVI_EMAIL and GUVI_PASSWORD
```

> **Note:** `pytest` is pinned to a version compatible with `pytest-bdd` (see `requirements.txt`). Selenium 4.6+ downloads the browser driver automatically.

---

## ▶️ Running the Tests

```bash
# Run everything (Chrome by default)
pytest

# Choose a browser
pytest --browser firefox
pytest --browser edge

# Headless mode
pytest --headless

# Run a single feature or scenario
pytest step_definitions/test_login_page_steps.py
pytest -k testcase_07
```

---

## 📊 Allure Report

Results are written to `reports/allure-results` on every run. With the [Allure command-line tool](https://allurereport.org/docs/install/) installed:

```bash
allure serve reports/allure-results
```

Failed tests automatically get a screenshot attached to the report.

---

## 🔐 Configuration

| File | Holds | Committed to Git? |
|---|---|---|
| `config/config.ini` | Base URL, login/register URLs, timeout, default browser | Yes |
| `.env` | `GUVI_EMAIL`, `GUVI_PASSWORD` | **No** (git-ignored) |

---

## 💡 Key Design Decisions

- **One browser per test** keeps scenarios independent, so no test depends on another's state.
- **Page-object fixtures** in `conftest.py` give every step a ready-to-use page object on the same browser.
- **Explicit waits only** – no `time.sleep()`.
- **Assertions live in step definitions**, locators live only in page objects.
- **Test data is separate from test logic** – invalid login cases are rows in a CSV, so a new case is a new row.

---

## 👩‍💻 Author

**Sowdha** – QA Automation Engineer
🔗 [GitHub](https://github.com/sowdha-t)