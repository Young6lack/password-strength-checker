# 🔐 Password Strength Checker

A beginner-friendly cybersecurity project built on **Ubuntu VM** to demonstrate authentication security concepts.

## ✨ Features
- Real-time password strength scoring (length + complexity)
- Checks passwords against real-world breaches using Have I Been Pwned API
- Strong password generator
- Clean, interactive web interface built with Streamlit

## 🛠️ Technologies Used
- Python 3
- Streamlit (web UI)
- Regular Expressions
- hashlib & requests (for breach checking)

## 📸 Screenshots

![Weak Password](screenshots/weak.png)
*Weak password detection*

![Strong Password](screenshots/strong.png)
*Strong password feedback*

![Password Generator](screenshots/generator.png)
*Strong password generator*

## 🚀 How to Run Locally
```bash
cd password-strength-checker
source venv/bin/activate
streamlit run app.py
**Live Demo**: [Try the Password Checker](https://young6lack-password-strength-checker-app-zsrqtu.streamlit.app/)
