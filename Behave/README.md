# Behave BDD Testing Framework - Orange HRM Login Tests

## 📋 Project Overview

This is a **Behavior-Driven Development (BDD)** automation testing project using **Behave** framework with **Selenium WebDriver**. It tests the login functionality of the Orange HRM application using human-readable feature scenarios.

### Technology Stack
- **Framework**: Behave (Python BDD framework)
- **Browser Automation**: Selenium WebDriver
- **Browser**: Firefox (via GeckoDriver)
- **Language**: Python
- **Target Application**: Orange HRM (https://opensource-demo.orangehrmlive.com)

---

## 📁 Project Structure

```
Behave/
├── features/                          # Feature files and test logic
│   ├── Login.feature                 # Feature file for basic login test
│   ├── stepParameter.feature         # Feature file for parameterized login test
│   ├── environment.py                # Behave hooks (setup/teardown)
│   └── steps/                        # Step implementation files
│       ├── Login.py                  # Step definitions for Login.feature
│       └── parameterPassing.py       # Step definitions for stepParameter.feature
├── driver/                           # WebDriver binaries
│   └── geckodriver.exe              # Firefox WebDriver
├── screenshots/                      # Screenshots captured on test failures
│   └── Perform_Login_functionality_failed.png
├── __pycache__/                     # Python cache files
└── README.md                        # This file
```

---

## 🎯 Features & Test Scenarios

### 1. **Login.feature** - Basic Login Test
**File**: `features/Login.feature`

Tests the standard login flow with valid credentials:
```gherkin
Feature: Orange Login
Scenario: Perform Login Operation
    Given  Launch browser and Navigate to Login
    When Enter Valid creds
    Then Verify title of the page
    And Close the browser
```

**Steps Implemented In**: `features/steps/Login.py`

| Step | Action |
|------|--------|
| Given | Launches Firefox browser and navigates to Orange HRM login page |
| When | Enters username "Admin" and password "admin123" and clicks Login |
| Then | Verifies the page title is "OrangeHRM" |
| And | Logs out and closes the browser |

**Status**: ✅ **PASSING**

---

### 2. **stepParameter.feature** - Parameterized Login Test
**File**: `features/stepParameter.feature`

Tests login with parameters passed directly in the feature file:
```gherkin
Feature: Login functionality with parameter passing
Scenario: Perform Login functionality
    Given Open browser and Navigate to Login page
    Then Enter username "Admin" and password "admin123"
    Then Verify title of the page after login
    And Perform Logout and close the browser
```

**Steps Implemented In**: `features/steps/parameterPassing.py`

| Step | Action |
|------|--------|
| Given | Launches Firefox browser and navigates to login page |
| Then | Enters provided username and password parameters and clicks Login |
| Then | Verifies the page title (Note: Currently has an intentional failure) |
| And | Logs out and closes the browser |

**Status**: ❌ **FAILING** (Intentional assertion failure for demonstration)

---

## 🔧 How Behave Execution Works

### Execution Flow:

```
1. behave command starts
   ↓
2. environment.py before_scenario() runs
   ├─ Initializes Firefox WebDriver
   └─ Stores driver in context.driver
   ↓
3. Feature file is read
   ↓
4. Each step is matched to step definition files (*.py in steps/)
   ├─ Step name is parsed and matched using @given, @when, @then decorators
   └─ Corresponding function is executed
   ↓
5. After all steps in scenario:
   ├─ If test PASSED → Clean teardown
   └─ If test FAILED → Take screenshot, then clean teardown
   ↓
6. environment.py after_scenario() runs
   ├─ Checks if scenario.status == "failed"
   ├─ If failed: Captures screenshot and saves to screenshots/
   └─ Closes the browser (always)
   ↓
7. Test report is displayed
```

---

## 🛠️ **Why Screenshots Are NOT Being Captured**

Based on your observations and the code structure, here's why screenshots may not be captured when tests fail:

### ✅ **Current Implementation (Correct)**
The `environment.py` file properly:
1. **Checks failure status**: `if scenario.status == "failed"`
2. **Creates directory**: Creates `screenshots/` folder if it doesn't exist
3. **Adds wait time**: Waits 2 seconds to ensure page content is rendered
4. **Captures screenshot**: Uses `context.driver.save_screenshot()`
5. **Handles errors**: Wraps in try-except blocks

### ⚠️ **Why Screenshots Might Be Blank**

The screenshot is blank because:
1. **Timing Issues**: The assertion fails very quickly, browser may not have rendered the page content yet
2. **Page Navigation**: When test fails during navigation, the page might be in a loading state

### 💡 **Solution**: Increase Wait Time
The `after_scenario()` hook already includes:
```python
time.sleep(2)  # Wait 2 seconds before capturing screenshot
```

If screenshots are still blank, increase this to 3-5 seconds:
```python
time.sleep(5)  # Wait 5 seconds for better page rendering
```

---

## 🔌 **Environment.py - Setup & Teardown Hooks**

**File**: `features/environment.py`

This is the **central control file** for test setup and cleanup:

### `before_scenario(context, scenario)`
- **When it runs**: Before each test scenario
- **Purpose**: Initialize the WebDriver
- **What it does**:
  ```python
  context.driver = webdriver.Firefox()  # Create Firefox instance
  ```

### `after_scenario(context, scenario)`
- **When it runs**: After each test scenario (regardless of pass/fail)
- **Purpose**: Handle failure screenshots and browser cleanup
- **What it does**:
  1. Checks if scenario failed
  2. If failed: Creates screenshots directory and captures screenshot
  3. Always: Closes the browser properly (cleanup)

---

## 📸 **Screenshot Storage**

- **Location**: `screenshots/` folder (created automatically)
- **Naming Convention**: `{scenario_name}_failed.png`
- **Example**: `Perform_Login_functionality_failed.png`
- **When Captured**: Only on test failures (scenario.status == "failed")

---

## 🚀 Running the Tests

### Run all tests:
```powershell
cd C:\Users\jana1\PycharmProjects\Behave
behave
```

### Run specific feature file:
```powershell
behave features/Login.feature
behave features/stepParameter.feature
```

### Run with verbose output:
```powershell
behave -v
```

### Run with tags (requires tags in feature files):
```powershell
behave -t @tag_name
```

### Clear old screenshots before running:
```powershell
rm "screenshots\*" -Force; behave
```

---

## 📊 Test Results Summary

### Current Test Status:

| Feature | Scenario | Status | Steps |
|---------|----------|--------|-------|
| Orange Login | Perform Login Operation | ✅ PASS | 4/4 |
| Login with Parameters | Perform Login functionality | ❌ FAIL | 3/4 |

**Execution Time**: ~1 minute (with implicit waits)

---

## 🔍 **Step Definition Files**

### **Login.py** (`features/steps/Login.py`)
Implements steps for the basic login test:
- Launches browser and navigates
- Enters credentials
- Verifies page title
- Performs logout

### **parameterPassing.py** (`features/steps/parameterPassing.py`)
Implements steps with parameter passing:
- Takes username and password as parameters from feature file
- Uses format: `@then(u'Enter username "{}" and password "{}"')`
- Parameters are extracted and passed to the function

---

## 🐛 **Current Issue Analysis**

### The Failing Test:
**Feature**: `stepParameter.feature` → `Perform Login functionality`

**Failure Point**: Step "Verify title of the page after login"

**Root Cause**:
```python
@then(u'Verify title of the page after login')
def verify_title_of_the_page(context):
    page_title=context.driver.title
    assert page_title!= "OrangeHRM"  # ❌ This assertion FAILS because title IS "OrangeHRM"
```

**The Problem**: 
- The assertion checks: `assert page_title != "OrangeHRM"`
- After successful login, the title IS "OrangeHRM"
- So the assertion fails (because "OrangeHRM" == "OrangeHRM")

**Fix**: Change the assertion to:
```python
assert page_title == "OrangeHRM"  # ✅ Correct assertion
```

---

## ⚙️ **GeckoDriver Setup**

The project uses **GeckoDriver** (Firefox WebDriver):
- **Location**: `driver/geckodriver.exe`
- **Browser**: Firefox
- **Alternative**: You can also use ChromeDriver for Chrome browser

---

## 📝 **Dependencies Required**

To run this project, install:
```powershell
pip install behave selenium
```

Or create a `requirements.txt`:
```
behave
selenium
```

Then install:
```powershell
pip install -r requirements.txt
```

---

## 💡 **Key Concepts**

### **BDD (Behavior-Driven Development)**
- Writes tests in human-readable Gherkin language
- Non-technical stakeholders can understand tests
- Feature files describe WHAT to test, step files describe HOW to test

### **Behave Framework**
- Python BDD framework
- Uses `@given`, `@when`, `@then` decorators for step matching
- Supports parameter passing in step definitions
- Automatic setup/teardown via environment.py hooks

### **Context Object**
- Shared object passed through all steps in a scenario
- Used to store: WebDriver, variables, data
- Example: `context.driver` (the WebDriver instance)

---

## 🎓 **Best Practices in This Project**

✅ **Good Practices**:
- ✅ Centralized driver management in `environment.py`
- ✅ Automatic screenshot capture on failures
- ✅ Proper browser cleanup (quit driver)
- ✅ Implicit waits for element loading
- ✅ Clear, readable step definitions
- ✅ Parameter passing in feature files

⚠️ **Areas to Improve**:
- Add explicit waits instead of only implicit waits
- Add more error handling
- Use Page Object Model for larger projects
- Add logging instead of print statements
- Parameterize the application URL
- Add test data management

---

## 🔗 **Useful Links**

- **Behave Documentation**: https://behave.readthedocs.io/
- **Selenium Python**: https://selenium-python.readthedocs.io/
- **Orange HRM Demo**: https://opensource-demo.orangehrmlive.com/

---

## 📝 **Summary**

This Behave project demonstrates:
1. ✅ BDD test automation with Selenium
2. ✅ Feature-based test organization
3. ✅ Step definition implementation
4. ✅ Setup/teardown hooks for test lifecycle
5. ✅ Screenshot capture on test failures
6. ✅ Parameter passing in tests

The project is ready for expansion with more scenarios, data-driven tests, and advanced Selenium features!

---

**Last Updated**: February 2026
**Project Status**: Active Development

