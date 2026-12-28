# 🔐 Password Generator

A Python-based web application that generates secure, customizable passwords using selected character categories and password length.

This project demonstrates the development and quality assurance of a web application, covering functional implementation, requirements analysis, test design, manual testing, automated testing, and test reporting.

---

## 📌 Table of Contents

- [Project Overview](#-project-overview)
- [Features](#-features)
- [Technology Stack](#-technology-stack)
- [Application Architecture](#-application-architecture)
- [Project Structure](#-project-structure)
- [Requirements and Business Rules](#-requirements-and-business-rules)
- [Testing Strategy](#-testing-strategy)
- [Test Documentation](#-test-documentation)
- [Getting Started](#-getting-started)
- [Running the Application](#-running-the-application)
- [Running the Tests](#-running-the-tests)
- [Test Reports and Coverage](#-test-reports-and-coverage)
- [Project Roadmap](#-project-roadmap)
- [API Endpoint](#-api-endpoint)
- [Security Considerations](#-security-considerations)
- [Future Improvements](#-future-improvements)

---

## 📖 Project Overview

The Password Generator is a browser-based application that allows users to generate random passwords based on their preferred configuration.

Users can customize password length and choose from four character categories:

- Uppercase letters (A–Z)
- Lowercase letters (a–z)
- Numbers (0–9)
- Special characters

The application validates user inputs, generates passwords using Python's cryptographically secure `secrets` module, and provides functionality to copy generated passwords to the clipboard.

It also estimates password strength and entropy based on password length and character diversity, displaying the results through a visual strength indicator.

Beyond application development, this project focuses on applying software testing principles and practices throughout the development lifecycle.

The testing process includes:

- Requirement analysis
- Test scenario and test case design
- Equivalence Partitioning
- Boundary Value Analysis
- Manual testing
- Unit testing
- Integration testing
- UI automation using Selenium
- Test execution and reporting

---

## ✨ Features

### Password Generation

- Generate random passwords with customizable configurations.
- Select individual or multiple character categories.
- Generate passwords using uppercase letters, lowercase letters, numbers, and special characters.
- Ensure every selected character category is represented in the generated password.
- Regenerate passwords using the same configuration.

### Password Customization

- Adjustable password length through a slider.
- Minimum password length: **8 characters**.
- Maximum password length: **64 characters**.
- Default password length: **12 characters**.

### Password Strength Estimation

- Estimate password strength based on length and character diversity.
- Calculate estimated entropy in bits.
- Classify passwords into four strength levels:
  - Weak
  - Moderate
  - Strong
  - Very Strong
- Display a visual strength indicator after successful password generation.
- Reset the strength indicator when password generation fails.

*Note: The strength and entropy values are simplified theoretical estimates, not a comprehensive security assessment.*

### User Interface

- Simple and intuitive browser-based interface.
- Real-time password length updates.
- Copy generated passwords to the clipboard.
- Visual password strength indicator.
- Success and validation messages.
- Input validation and error handling.

---

## 🛠 Technology Stack

| Category | Technology |
|---|---|
| Programming Language | Python |
| Backend Framework | Flask |
| Frontend | HTML, CSS, JavaScript |
| Password Generation | Python `secrets` module |
| Unit Testing | pytest |
| Integration Testing | pytest |
| UI Automation | Selenium WebDriver |
| Test Reporting | pytest-html |
| Code Coverage | pytest-cov |
| Version Control | Git |
| Repository Hosting | GitHub |

---

## 🏗 Application Architecture

The application follows a simple client-server architecture.

### 1. Frontend

The frontend is developed using HTML, CSS, and JavaScript.

It provides the interface through which users:

- Configure password length.
- Select character categories.
- Request password generation.
- View generated passwords.
- View estimated password strength and entropy.
- Copy passwords to the clipboard.

JavaScript handles user interactions and communicates with the Flask backend through HTTP requests.

### 2. Backend

The backend is developed using Flask.

It is responsible for:

- Receiving password generation requests.
- Validating incoming data.
- Calling the password generation module.
- Calculating password strength and estimated entropy.
- Returning generated passwords and strength information or appropriate error responses.

### 3. Password Generation Module

The password generation logic is maintained separately in `password_generator.py`.

It uses Python's `secrets` module to generate cryptographically secure random selections.

The module also contains the password strength estimation logic, which calculates estimated entropy and assigns a strength classification.

Separating this logic from the Flask application makes it easier to maintain and independently test the core functionality.

### Application Workflow

1. The user selects password length and character categories.
2. The frontend sends the configuration to the Flask backend.
3. The backend validates the request.
4. The password generation module generates a password.
5. The backend estimates password strength and entropy.
6. The backend returns the results as a JSON response.
7. The frontend displays the generated password and strength indicator.
8. The user can copy the password to the clipboard.

---

## 📂 Project Structure

```text
password-generator/
│
├── app.py
├── password_generator.py
├── requirements.txt
├── manual_test.py
│
├── templates/
│   └── index.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── script.js
│
├── tests/
│   ├── conftest.py
│   │
│   ├── unit/
│   │   └── test_password_generator.py
│   │
│   ├── integration/
│   │   └── test_app_routes.py
│   │
│   └── ui/
│       └── test_password_generator_ui.py
│
└── test-documentation/
    ├── requirements.md
    ├── test-scenarios.md
    └── test-cases.md
```

**Note:** The `venv/`, test reports, coverage reports, and other generated files are excluded from the repository where applicable.

---

## 📋 Requirements and Business Rules

The application follows a set of functional requirements, business rules, and non-functional requirements.

Some of the key business rules include:

| ID | Business Rule |
|---|---|
| BR-01 | Minimum password length must be 8 characters. |
| BR-02 | Maximum password length must be 64 characters. |
| BR-03 | Default password length must be 12 characters. |
| BR-04 | At least one character category must be selected. |
| BR-05 | Generated passwords must contain only characters from selected categories. |
| BR-06 | Password generation must use Python's `secrets` module. |
| BR-07 | Generated passwords must not be stored or logged. |
| BR-08 | Every selected character category must be represented at least once. |
| BR-09 | Password strength estimation must consider password length and character diversity. |
| BR-10 | Password entropy must be estimated and returned in bits. |

For the complete list of requirements and acceptance criteria, refer to:

[`test-documentation/requirements.md`](test-documentation/requirements.md)

---

## 🧪 Testing Strategy

Testing was approached at multiple levels to validate both individual components and the complete application workflow.

### 1. Manual Testing

Manual testing was performed to verify the application's core functionality and user interactions.

Areas covered include:

- Password generation with different configurations.
- Password length customization.
- Character category selection.
- Input validation.
- Error message handling.
- Clipboard functionality.
- Password regeneration.
- Password strength indicator behavior.
- Basic UI behavior.

### 2. Unit Testing

Unit tests validate individual functions in `password_generator.py`.

The tests focus on:

- Password generation.
- Password length validation.
- Character category selection.
- Inclusion of selected character categories.
- Exclusion of unselected character categories.
- Invalid input handling.
- Boundary conditions.
- Password strength estimation.
- Entropy calculation.
- Strength classification.

**Testing techniques applied:**

- Equivalence Partitioning
- Boundary Value Analysis
- Parameterized Testing

### 3. Integration Testing

Integration tests validate the interaction between the Flask application and its underlying password generation module.

The tests cover:

- Application homepage availability.
- Valid password generation requests.
- Minimum and maximum password lengths.
- Invalid request payloads.
- Missing configuration data.
- Invalid password generation configurations.
- Password strength and entropy in successful responses.
- Appropriate HTTP status codes and responses.

### 4. UI Automation Testing

Selenium WebDriver is used to automate browser-based test scenarios.

The UI automation suite validates:

- Default application configuration.
- Password generation for individual character categories.
- Password generation using multiple categories.
- Minimum and maximum password length behavior.
- Validation when no character category is selected.
- Password length slider behavior.
- Clipboard functionality.
- Complete password generation and copy workflows.
- Password regeneration using the same configuration.
- Password strength indicator visibility.
- Password strength and entropy information.
- Strength indicator reset when password generation fails.

Explicit waits are used where necessary to synchronize test execution with browser interactions and application responses.

---

## 📚 Test Documentation

Test documentation is maintained separately to keep requirements, scenarios, and detailed test cases organized.

| Document | Description |
|---|---|
| [Requirements](test-documentation/requirements.md) | Functional requirements, business rules, non-functional requirements, and acceptance criteria. |
| [Test Scenarios](test-documentation/test-scenarios.md) | High-level test scenarios covering the application's functionality. |
| [Test Cases](test-documentation/test-cases.md) | Detailed test cases with test steps and expected results. |

---

## 🚀 Getting Started

Follow the steps below to set up and run the application locally.

### Prerequisites

Make sure the following are installed:

- Python 3.9 or later
- Git
- Google Chrome (required for the Selenium UI automation tests)

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/password-generator.git
```

Navigate to the project directory:

```bash
cd password-generator
```

### 2. Create a Virtual Environment

```bash
python3 -m venv venv
```

### 3. Activate the Virtual Environment

**macOS / Linux:**

```bash
source venv/bin/activate
```

**Windows:**

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
python -m pip install --upgrade pip
```

Install the required packages:

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Application

Once the dependencies are installed, start the Flask application:

```bash
python app.py
```

The application will be available at:

```text
http://127.0.0.1:5000/
```

Open the URL in your browser to access the Password Generator.

To stop the application, press `CTRL + C` in the terminal.

---

## 🧪 Running the Tests

Make sure your virtual environment is activated before running the tests.

### Run All Tests

```bash
pytest tests/ -v
```

### Run Unit Tests

```bash
pytest tests/unit/ -v
```

### Run Integration Tests

```bash
pytest tests/integration/ -v
```

### Run UI Automation Tests

```bash
pytest tests/ui/ -v
```

### Run a Specific Test

```bash
pytest tests/ui/test_password_generator_ui.py -k regenerate -v
```

The UI automation tests use Selenium WebDriver to launch Chrome. Selenium Manager is used to manage the required browser driver.

---

## 📊 Test Reports and Coverage

### HTML Test Report

Generate a detailed HTML test execution report using `pytest-html`:

```bash
pytest tests/ -v --html=test-report.html --self-contained-html
```

Open `test-report.html` in a browser to review the execution results.

### Code Coverage Report

Generate a code coverage report using `pytest-cov`:

```bash
pytest tests/ --cov=app --cov=password_generator --cov-report=term-missing --cov-report=html
```

This command provides:

- Terminal-based coverage results.
- Identification of uncovered lines.
- An HTML coverage report.

The HTML coverage report is generated inside the `htmlcov/` directory.

Open `htmlcov/index.html` in a browser to explore the report.

**Latest recorded coverage results:**

| Module | Coverage |
|---|---:|
| `password_generator.py` | 100% |
| `app.py` | 95% |
| **Overall** | **99%** |

The uncovered line in `app.py` belongs to the `app.run(debug=True)` entry-point block, which is not executed when the module is imported by the test suite.

**Note:** Python code coverage measures the execution of the backend Python modules. It does not measure JavaScript or CSS coverage.

---

## 🗺️ Project Roadmap

### Completed
- [x] Password generation using Python's `secrets` module.
- [x] Customizable password length.
- [x] Character category selection.
- [x] Input validation and error handling.
- [x] Copy generated passwords to clipboard.
- [x] Password strength estimation.
- [x] Entropy estimation and strength classification.
- [x] Visual password strength indicator.
- [x] Unit, integration, and UI automation tests.
- [x] Test documentation and coverage reporting.

### Planned
- [ ] Introduce configurable password complexity rules.
- [ ] Add support for excluding ambiguous characters.
- [ ] Improve accessibility and responsive UI testing.
- [ ] Add cross-browser UI automation.
- [ ] Integrate automated test execution through GitHub Actions.
- [ ] Expand negative test scenarios.

---

## 🔌 API Endpoint

The application exposes an endpoint for password generation.

### Generate Password

| Property | Value |
|---|---|
| Endpoint | `/generate` |
| HTTP Method | `POST` |
| Content-Type | `application/json` |

**Sample Request:**

```json
{
    "length": 12,
    "options": {
        "uppercase": true,
        "lowercase": true,
        "numbers": true,
        "symbols": false
    }
}
```

**Successful Response:**

```json
{
    "password": "Example123ABC",
    "strength": "Strong",
    "entropy": 71.5
}
```

The values above are illustrative. The actual generated password, strength classification, and entropy depend on the generated password.

**Error Response:**

Invalid configurations return an appropriate error message with HTTP status code `400`.

Example:

```json
{
    "error": "Select at least one character category."
}
```

---

## 🔒 Security Considerations

Password security is an important consideration in this project.

The following practices are implemented:

- Python's `secrets` module is used instead of the standard pseudo-random `random` module.
- Passwords are generated using the selected character categories.
- Every selected character category is represented in the generated password.
- Password generation inputs are validated before processing.
- Generated passwords are not intentionally stored or logged by the application.
- The frontend provides clipboard functionality without requiring passwords to be saved on the server.

**Important:** This is an educational portfolio project. Although it uses cryptographically secure password generation, it has not undergone an independent security audit and should not be treated as a formally security-certified product.

---

## 🔮 Future Improvements

Potential enhancements for future iterations include:

- Introduce configurable password complexity rules.
- Add support for excluding ambiguous characters.
- Improve accessibility and responsive UI testing.
- Add cross-browser UI automation.
- Integrate automated test execution through GitHub Actions.
- Expand test coverage and introduce additional negative test scenarios.

---

**Focus Areas:** Python Development | Flask | Manual Testing | Test Automation | Selenium | pytest | Software Quality Assurance
