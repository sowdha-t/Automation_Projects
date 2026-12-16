# OrangeHRM Automation Testing – Selenium with Python

## Project Overview

This project automates key functional workflows of the OrangeHRM application using **Python, Selenium WebDriver and Pytest**.

The objective is to validate critical HR management functionalities, including user authentication, employee creation, user management, leave management and employee claim requests.

The framework follows the **Page Object Model (POM)** design pattern to promote code reusability, maintainability and separation of test logic from page-specific interactions.

The project also incorporates data-driven testing, explicit waits, HTML test reporting, failure screenshot capture and Jenkins-based Continuous Integration.

**Application Under Test:** OrangeHRM Demo  
**Application URL:** https://opensource-demo.orangehrmlive.com/

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Selenium WebDriver | Browser automation |
| Pytest | Test execution and test management |
| pytest-html | HTML test reporting |
| openpyxl | Reading Excel test data |
| python-dotenv | Managing environment variables and credentials |
| ConfigParser | Reading framework configuration |
| Jenkins | Continuous Integration |
| Git & GitHub | Version control and source code management |

---

## Framework Architecture

The framework follows the Page Object Model (POM), separating test scenarios, page interactions, test data and configuration.

### Project Structure

```text
OrangeHRM_Automation_Selenium/
│
├── config/
│   └── config.ini
│
├── pages/
│   ├── base_page.py
│   ├── login_page.py
│   ├── dashboard_page.py
│   ├── add_employee_page.py
│   ├── user_management_page.py
│   ├── forgot_password_page.py
│   ├── my_info_page.py
│   ├── assign_leave_page.py
│   ├── leave_entitlements_page.py
│   └── claim_page.py
│
├── test-data/
│   ├── login-credentials.xlsx
│   └── employee and workflow test data files
│
├── tests/
│   ├── test_login.py
│   ├── test_home_page.py
│   ├── test_dashboard.py
│   ├── test_add_employee.py
│   ├── test_user_management.py
│   ├── test_forgot_password.py
│   ├── test_my_info.py
│   ├── test_assign_leave.py
│   └── test_claim.py
│
├── utils/
│   └── excel_reader.py
│
├── logs/
├── reports/
├── .env
├── .env.example
├── .gitignore
├── conftest.py
├── pytest.ini
├── requirements.txt
└── Jenkinsfile
```

## Automated Test Scenarios

The project covers the following 10 functional test cases.

### TC-01: Login Functionality – Data-Driven Testing

**Objective:** Validate login functionality using multiple combinations of valid and invalid credentials.

**Test coverage:**
- Login with valid Admin credentials.
- Login with valid Employee credentials.
- Validate login with an invalid username.
- Validate login with an invalid password.
- Validate login with both invalid username and password.
- Verify successful login and logout.

**Implementation:**
- Externalized login test data in an Excel workbook.
- Used `openpyxl` to read test data.
- Used Pytest parameterization to execute multiple login scenarios.

### TC-02: Home Page URL Accessibility

**Objective:** Verify that the OrangeHRM application home page is accessible.

**Test coverage:**
- Navigate to the application URL.
- Validate successful page accessibility.
- Verify navigation to the login page.

### TC-03: Login Page Fields Visibility

**Objective:** Verify the visibility of login page elements.

**Test coverage:**
- Validate username field visibility.
- Validate password field visibility.
- Validate login button visibility.

### TC-04: Dashboard Menu Visibility and Navigation

**Objective:** Verify that the main dashboard menu items are visible and navigable after successful Admin login.

**Test coverage:**
- Verify visibility of the following menu items:
  - Admin
  - PIM
  - Leave
  - Time
  - Recruitment
  - My Info
  - Performance
  - Dashboard
- Verify that the menu items are clickable.
- Validate navigation using URL fragments.

### TC-05: Create a New Employee and Validate Login

**Objective:** Verify employee creation functionality and validate that the newly created employee can log in.

**Test coverage:**
- Navigate to the Add Employee page.
- Enter employee details.
- Enable Create Login Details.
- Generate a unique username.
- Configure employee login credentials.
- Save employee information.
- Validate successful employee creation.
- Log out from the Admin account.
- Log in using the newly created employee credentials.
- Validate successful employee dashboard access.

### TC-06: User Management

**Objective:** Verify that newly created employee login details are available in the User Management section.

**Test coverage:**
- Navigate to Admin → User Management.
- Search for the newly created username.
- Validate the username.
- Validate the associated employee name.
- Verify the matching user record.

### TC-07: Forgot Password Functionality

**Objective:** Validate the Forgot Password workflow.

**Test coverage:**
- Navigate to the login page.
- Select Forgot your password?
- Enter the registered username.
- Submit the password reset request.
- Validate the application's response.

**Known application limitation:**

The OrangeHRM demo application consistently returns a password-reset failure message instead of confirming that a reset link was sent.

The test is retained in the suite and marked as an expected failure (`xfail`) to document this known application limitation without silently skipping the scenario.

### TC-08: My Info Navigation

**Objective:** Verify navigation across the My Info module.

**Test coverage:**

Validate navigation to the following sections:

- Personal Details
- Contact Details
- Emergency Contacts
- Dependents
- Immigration
- Job
- Salary
- Report-to
- Qualifications
- Memberships

Verify the corresponding navigation URL and section heading.

### TC-09: Assign Leave

**Objective:** Verify the leave entitlement and leave assignment workflow.

**Test coverage:**
- Log in as Admin.
- Navigate to Leave → Entitlements.
- Select an existing employee.
- Add leave entitlement.
- Select the leave type.
- Validate the updated leave balance.
- Navigate to Assign Leave.
- Select the employee and leave type.
- Enter leave dates and comments.
- Submit the leave request.
- Navigate to Leave List.
- Search for the assigned leave record.
- Validate employee name, leave date, leave type, balance, leave taken, status and comment.

### TC-10: Initiate Claim Request

**Objective:** Verify the employee claim submission workflow.

**Test coverage:**
- Log in using the employee account.
- Navigate to Claim → Submit Claim.
- Initiate a new claim request.
- Capture the generated claim reference ID.
- Add expense details.
- Submit the claim.
- Navigate to My Claims.
- Search using the generated reference ID.
- Validate the claim details, including:
  - Reference ID
  - Event
  - Description / Remarks
  - Currency
  - Submitted date
  - Status
  - Amount

---

## Framework Features

### 1. Page Object Model (POM)

- Separate page classes for application pages.
- Reusable page interaction methods.
- Centralized locator management.
- Separation of test implementation and page-level actions.

### 2. Explicit Waits

Uses Selenium explicit waits to synchronize browser interactions with application behaviour.

Examples include:
- Element visibility.
- Element clickability.
- URL navigation.
- Dynamic element loading.
- Handling DOM refreshes.

### 3. Data-Driven Testing

- Externalized login test data using Excel.
- Pytest parameterization for executing multiple test scenarios.
- Environment variables for sensitive credentials.

### 4. Configuration Management

- Application URL and browser settings maintained in `config.ini`.
- Environment-specific credentials maintained in `.env`.
- `.env.example` provided as a reference for required environment variables.

### 5. Test Reporting

- Pytest HTML reports generated using `pytest-html`.
- Failure screenshots captured and attached to the HTML report.
- Reports archived through Jenkins.

### 6. Continuous Integration with Jenkins

The project is integrated with Jenkins to execute automated tests through a pipeline.

The pipeline includes:

1. Source code checkout from GitHub.
2. Python virtual environment setup.
3. Dependency installation.
4. Test execution using Pytest.
5. HTML report generation.
6. Test report publishing and archiving.

Sensitive credentials are supplied through Jenkins credential management rather than being hardcoded in the source code.

---

## Installation and Setup

### Prerequisites

Ensure the following are installed:

- Python 3.x
- Google Chrome
- Git
- Jenkins (for CI execution)

### 1. Clone the Repository

```bash
git clone https://github.com/sowdha-t/Automation_Projects.git
```

Navigate to the project directory:

```bash
cd Automation_Projects/OrangeHRM_Automation_Selenium
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment.

**Windows:**

```bash
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root using `.env.example` as a reference.

Add the required application credentials:

```text
ADMIN_USER=your_admin_username
ADMIN_PASSWORD=your_admin_password

EMPLOYEE_USER=your_employee_username
EMPLOYEE_PASSWORD=your_employee_password
```

Use the actual environment variable names expected by the framework.

**Important:** Do not commit `.env` or actual credentials to GitHub.

### 5. Configure Application Settings

Update `config/config.ini` with the required application URL, browser and timeout settings.

---

## Test Execution

### Execute All Tests

```bash
pytest
```

### Execute Tests with HTML Reporting

```bash
pytest --html=reports/report.html --self-contained-html
```

### Execute Smoke Tests

```bash
pytest -m smoke
```

### Execute Regression Tests

```bash
pytest -m regression
```

### Execute a Specific Test File

```bash
pytest tests/test_login.py
```

### Execute a Specific Test Case

```bash
pytest tests/test_add_employee.py
```

Refer to `pytest.ini` for the configured markers and default execution options.

---

## Challenges and Learning Outcomes

During framework development, the following practical automation challenges were addressed:

- Implementing reusable page interactions using the Page Object Model.
- Handling dynamic elements and asynchronous application responses.
- Synchronizing test execution using explicit waits.
- Handling quickly disappearing success notifications.
- Working with custom dropdowns and scrollable option containers.
- Handling responsive navigation menus.
- Managing dynamically generated employee usernames.
- Reading external Excel test data.
- Handling application-specific limitations in password reset functionality.
- Capturing failure screenshots and attaching them to HTML reports.
- Integrating Selenium automation with Jenkins.
- Managing credentials securely through environment variables and Jenkins credentials.

---

## Future Enhancements

Potential improvements include:

- Integrating Allure reporting.
- Enhancing reusable test utilities.
- Extending regression coverage.
- Improving CI execution and test result analysis.

---

## Author

**Sowdha Thangadurai**

Python Automation Testing | Selenium | Pytest | Playwright

This project is part of my Python Automation Testing portfolio, demonstrating practical experience in UI automation, framework development, functional testing and Continuous Integration.