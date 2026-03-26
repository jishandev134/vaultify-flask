
# 🔐 Vaultify – Secure Password & Notes Vault

[![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-Web%20App-black?logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![Render](https://img.shields.io/badge/Deployed%20on-Render-46c8ff?logo=render&logoColor=white)](https://render.com/)
[![GitHub stars](https://img.shields.io/github/stars/jishandev134/vaultify-flask?style=social)](https://github.com/jishandev134/vaultify-flask/stargazers)

> [!IMPORTANT]
> **Evolution Notice:** This repository contains the initial monolithic prototype of Vaultify. It was built to demonstrate core competencies in **Stateless Authentication (JWT)** and **Symmetric Encryption**. I am currently developing **Vaultify-Pro**, which features a modular architecture, PostgreSQL, Argon2id hashing, and AWS KMS integration.

---

**Vaultify** is a **secure web application** that allows users to store **passwords, API keys, recovery codes, credentials, and confidential notes** safely in an encrypted vault using **Fernet AES-256 encryption**, protected with **JWT-based authentication**.

A powerful project to showcase backend security, API development, authentication, encryption practices, UI and deployment skills.


---

## 🚀 Features

- **User Authentication (JWT)**
  - Signup / Login / Logout
  - Token-based protected routes
- **End-to-End Encryption**
  - Fernet encryption before saving to DB
  - Even leaked DB cannot reveal data
- **Vault CRUD**
  - Add / View / Delete secure items
- **Modern Responsive UI**
  - Landing page + Login & Signup screens + Dashboard
- **Role-based Access**
  - Users can access only their own encrypted data
- **Production Deployment (Render + Gunicorn)**

---

## 🖥️ Live Demo
🔗 **Live App:** https://vaultify-191h.onrender.com/
---

## 📂 Project Structure
```
vaultify/
│── app.py # Main Flask application
│── models.py # Database models
│── auth.py # Authentication + JWT handling
│── crypto_utils.py # Encryption & decryption
│── requirements.txt # Dependencies
│── Procfile # Gunicorn process file for Render
│── runtime.txt # Python runtime version
│── .gitignore # Excluded files (db, env, venv)
│
├── templates/
│ └── index.html # UI file
│
└── static/
  └── styles.css # Custom UI styling
```

---

## ⚙️ Installation

1. **Clone the repository**
```bash
git clone https://github.com/jishandev134/vaultify-flask.git
cd vaultify-flask
```

2. **Create a virtual environment**
```bash
python -m venv venv
# mac/linux
source venv/bin/activate
# windows
venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure .env file**
Create a file named .env in the root:
```bash
SECRET_KEY=<your-secret-key>
JWT_SECRET=<your-jwt-secret>
FERNET_KEY=<your-fernet-key>
DATABASE_URL=sqlite:///vault.db
```
5. **Run the app**
```bash
python app.py
```
---

## 🛠️ Tech Stack

| Layer | Technology |
|--------|------------|
| **Backend Framework** | Flask |
| **Database** | SQLite (upgradeable to PostgreSQL) |
| **ORM** | SQLAlchemy |
| **Security / Encryption** | JWT Authentication, Cryptography (Fernet AES-256 Encryption) |
| **Frontend** | HTML, CSS, JavaScript |
| **API Style** | RESTful API |
| **Deployment** | Render + Gunicorn |
| **Environment Management** | python-dotenv |
| **Version Control** | Git & GitHub |
| **Tools / IDE** | VS Code |

---

## 👤 Author
**Jishan Khan**
💼 [LinkedIn](https://www.linkedin.com/in/jishan-khan-ba5880342) | 💻 [GitHub](https://github.com/jishandev134)

