![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Selenium](https://img.shields.io/badge/Selenium-WebDriver-brightgreen)
![Behave](https://img.shields.io/badge/Framework-Behave-orange)
![Status](https://img.shields.io/badge/Build-Local_Execution-success)

# 🛍️ Selenium Shopping – BDD Automation Framework (Behave + Selenium + Python)

This is an industry-level, scalable UI automation framework built for  
**AutomationExercise.com** using **Python, Selenium WebDriver, Behave (BDD), and Page Object Model (POM)**.

The framework is clean, modular, config-driven, CI/CD-friendly and suitable for **real-time projects + interview showcase**.

---

## 🧩 Tech Stack

- **Language:** Python 3.10+  
- **Automation:** Selenium WebDriver  
- **Framework:** Behave (BDD)  
- **Design Pattern:** Page Object Model (POM)  
- **Reporting:** HTML (behave-html-formatter)  
- **Version Control:** Git & GitHub  
- **IDE:** VS Code / PyCharm  

---

## 📂 Project Folder Structure

Selenium_shopping/
│
├── config/
│ └── config.json
│
├── features/
│ ├── login_valid.feature
│ ├── login_invalid.feature
│ ├── register_user.feature
│ ├── environment.py
│ └── steps/
│ ├── common_steps.py
│ ├── login_valid_steps.py
│ ├── login_invalid_steps.py
│ └── register_steps.py
│
├── pages/
│ ├── Home_page.py
│ ├── Loginpage.py
│ └── SignupPage.py
│
├── utilities/
│ ├── driver_setup.py
│ └── common_utils.py
│
├── reports/
│ ├── report.html
│ └── screenshots/
│
├── requirements.txt
├── .gitignore
└── README.md


---

## ⚙️ Configuration File

**`config/config.json`**

```json
{
  "base_url": "https://automationexercise.com/",
  "user": {
    "name": "chinna",
    "email": "chinna@test.com",
    "password": "Test@123"
  }
}

```
The framework is completely config-driven — no hard-coded URLs or credentials.

🏗️ Framework Architecture (Real-Time Design)
1️⃣ BDD Layer (features + steps)

Defines WHAT to test

Step files contain user actions

No Selenium code inside steps

Steps call Page Object methods only

2️⃣ POM Layer (pages/)

Each page has its own class

Contains locators and Selenium actions

Improves maintainability and reuse

3️⃣ Utilities Layer

driver_setup.py → initializes WebDriver

common_utils.py → takes screenshots for failed steps

Extendable for logging, waits, wrappers

4️⃣ Config Layer

Holds base URL and user data

Loaded once via environment.py into Behave context

5️⃣ Reporting Layer

HTML reports stored under reports/

Screenshots stored under reports/screenshots/

🚀 How to Run Tests
1️⃣ Install dependencies
pip install -r requirements.txt


requirements.txt contains:

behave
selenium
behave-html-formatter

2️⃣ Run all tests
behave

3️⃣ Run tests with HTML Report
behave -f behave_html_formatter:HTMLFormatter -o reports/report.html


Open:

reports/report.html

4️⃣ Run test by tags (optional)
behave --tags=@smoke
behave --tags=@regression

📸 Screenshots (Failure Handling)

Failed steps automatically trigger screenshots stored in:

reports/screenshots/


Generated using:

<step_name>_<timestamp>.png


Hook implemented in after_step() inside environment.py.

🧰 Utilities
🔹 driver_setup.py

Creates and configures Chrome WebDriver

Maximizes window

Applies implicit wait

Driver is created once using before_all

🔹 common_utils.py

Takes screenshots on step failure

Stores them under reports/screenshots/

Uses absolute path to avoid OS/path issues

🧪 Scenarios Covered
✔️ Valid Login

Navigate to home page

Click Signup/Login

Enter valid credentials

Verify Logged in as chinna

❌ Invalid Login

Enter invalid email/password

Validate error:
"Your email or password is incorrect!"

📝 Registration

Base structure added, can be expanded

🎤 Interview Explanation

Use this in interviews:

“I built a BDD + Selenium + POM framework that is fully config-driven.
Driver setup, page objects, utilities, and test logic are separated for maintainability.
Screenshots on failure, reusable page methods, explicit waits, HTML reports,
and real folder structure make it production-ready.”

🌟 Future Enhancements

Allure Reporting

Parallel Execution

Jenkins CI/CD Integration

Advanced Logging

Full Registration, Cart, Checkout modules

Page-level wrapper functions

👨‍💻 Author
Jagadeesh Puppala
Python | Selenium | BDD | Playwright | API | Manual Testing

GitHub: https://github.com/jagadeeshpuppala5/

Email: jagadeesh.puppala5@gmail.com