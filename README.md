# Automated Web Testing Framework (Python + Selenium + Pytest)

This project is a **sample automated testing framework** built with **Python, Selenium, and Pytest**.  
It follows the **Page Object Model (POM)** design pattern to keep test cases clean and maintainable.  
The framework is **CI-ready** and runs automated tests on **GitHub Actions** across **Chrome** and **Firefox** browsers, generating detailed HTML reports.

---

## 🚀 Features

- **Page Object Model (POM):** Clean separation of page locators and test logic.  
- **Cross-browser testing:** Runs on Chrome and Firefox (via GitHub Actions matrix strategy).  
- **Headless execution:** CI runs tests without opening a visible browser.  
- **HTML test reports:** Automatically generated with `pytest-html`.  
- **CI Integration:** Configured with GitHub Actions to run on every push/pull request.  

---

## 📂 Project Structure

```
testingpro/
├─ tests/
│  ├─ __init__.py
│  ├─ pages/
│  │  ├─ __init__.py
│  │  └─ login_page.py          # Page Object (locators & actions)
│  └─ test_login.py             # Test cases (success, failure, etc.)
├─ pytest.ini                   # Pytest configuration
├─ requirements.txt              # Dependencies
└─ .github/workflows/
   └─ python-tests.yml          # GitHub Actions CI pipeline
```

---

## ⚙️ Installation & Setup (Local)

### 1. Clone the repo
```bash
git clone https://github.com/your-username/testingpro.git
cd testingpro
```

### 2. Create virtual environment
```bash
python -m venv .venv
source .venv/bin/activate   # Mac/Linux
.venv\Scripts\activate      # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

---

## 🧪 Running Tests Locally

### Run all tests
```bash
pytest -v --html=report.html
```

### Run tests in Chrome
```bash
BROWSER=chrome pytest -v --html=report.html
```

### Run tests in Firefox
```bash
BROWSER=firefox pytest -v --html=report.html
```

After the run, open `report.html` in your browser to view results.

---

## ☁️ Continuous Integration (CI)

This project uses **GitHub Actions** for CI.

Whenever you push or open a pull request to `main` branch:
- The workflow installs Python & dependencies.
- Runs tests in Chrome & Firefox (headless mode).
- Uploads test reports as build artifacts.

You can find reports under **Actions** → **Latest Workflow Run** → **Artifacts**.

---

## 📝 Example Test Cases

- **Successful Login:** Valid username/password shows success message.
- **Failed Login:** Invalid credentials show error message.

Easily extendable to cover:
- Empty fields validation
- UI checks
- Navigation tests
- Regression suites

---

## 🔮 Next Steps (Optional Enhancements)

- Parallel test execution (`pytest-xdist`).
- Integration with Allure Reports for advanced dashboards.
- Test data-driven execution with CSV/Excel.
- Dockerized test environment.

---

## 👤 Author

**Nithesh Ramesh**  
[nitheshr5](https://github.com/nitheshr5)