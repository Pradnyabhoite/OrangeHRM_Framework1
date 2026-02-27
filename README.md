<<<<<<< HEAD
# OrangeHRM Automation Framework

## 📖 Project Overview
This project is a Hybrid Test Automation Framework developed using Selenium with Python and Pytest.  
It automates the login functionality of OrangeHRM demo application.

Application URL:
https://opensource-demo.orangehrmlive.com/web/index.php/auth/login

---

## 🛠 Tech Stack Used

- Python
- Selenium WebDriver
- Pytest
- Page Object Model (POM)
- Hybrid Framework Design
- WebDriver Manager
- Allure Reports

---

## 📂 Project Structure

Project
│
├── conftest.py
├── testCases
├── pageObjects
├── utilities
├── reports
├── requirements.txt
└── README.md

---

## 🚀 How to Setup Project

### 1️⃣ Clone the Repository

git clone <your-github-link>

### 2️⃣ Create Virtual Environment

python -m venv venv

### 3️⃣ Activate Environment

Windows:
venv\Scripts\activate

### 4️⃣ Install Dependencies

pip install -r requirements.txt

---

## ▶ How to Run Tests

Run in Chrome (default):
pytest -v

Run in Firefox:
pytest -v --browser=firefox

Run in Edge:
pytest -v --browser=edge

---

## 📊 Generate Allure Report

pytest --alluredir=allure-results
allure serve allure-results

---

## ✨ Framework Features

✔ Page Object Model  
✔ Cross Browser Testing  
✔ Command Line Browser Selection  
✔ Logging & Reporting  
✔ Scalable Structure  
✔ Easy Maintenance  

---

## 👩‍💻 Author

Pradnya
Automation Test Engineer
=======
# OrangeHRM_Framework1
Today, I designed and implemented a complete end-to-end automation framework using Python, Selenium, and Pytest for the OrangeHRM demo application. I structured it using the Page Object Model, created a reusable Base Page, added a config file , implemented logging for execution tracking, and integrated HTML and Allure reports for result reporting
>>>>>>> 0fbb9c20048453896749eb14ef75ed7ac17d1b38
