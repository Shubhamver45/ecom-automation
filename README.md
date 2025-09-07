# 🛒 E-commerce Order Automation Project

> End-to-end automation project that simulates placing an order on a mock e-commerce form, validates the result, and captures **screenshots on failure**. Runs in **GitHub Actions CI/CD** for continuous testing.

---

## 🎯 Project Goal
This project automates the process of placing a product order through a simple web form:
- Uses **Selenium** for realistic browser interaction.  
- Validates that the order confirmation page appears.  
- Captures **screenshots on test failure** for faster debugging.  
- Runs automatically in **GitHub Actions** CI/CD pipeline.  

---

## 🛠 Tech Stack
- **Python 3.11+** — core language  
- **Flask** — backend server & order form  
- **Selenium + WebDriver Manager** — browser automation  
- **Pytest** — testing framework  
- **TailwindCSS + JavaScript** — frontend dashboard  
- **GitHub Actions** — CI/CD  

---

## 📂 Project Structure
e-commerce-automation/
├─ app.py # Flask server (form + endpoints)
├─ runner.py # Selenium test runner
├─ requirements.txt
├─ templates/ # HTML templates (order form + success page)
├─ static/js/ # JS for dashboard interactions
├─ tests/test_end_to_end.py # Pytest E2E test
├─ screenshots/ # Failure screenshots (auto-created)
└─ .github/workflows/ci.yml # GitHub Actions pipeline


---

## ⚡ Quick Start (Local)

### 1. Clone repo & setup virtual environment
```bash
git clone https://github.com/yourusername/e-commerce-automation.git
cd e-commerce-automation
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\Activate.ps1
pip install -r requirements.txt
