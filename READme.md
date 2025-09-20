# 💰 Finance Dashboard (Reflex + Django Hybrid)

A personal finance dashboard built with [Reflex](https://reflex.dev/) for the frontend and Django as the backend API (for goals, transactions, and reports).  

This project started as an experiment to learn **state management in Reflex**, and evolved into a hybrid app:  
- Reflex handles **UI + Authentication state**  
- Django provides APIs for **transactions and goals**  

---

## 🚀 Features
- 📊 Track income & expenses  
- 🎯 Set and monitor financial goals  
- 🔐 Built-in Reflex Auth (simple login/register)  
- 🔄 API integration with Django backend  
- ⚡ Real-time state management  

---

## 🛠️ Tech Stack
- **Frontend** → [Reflex](https://reflex.dev/) (Python fullstack framework)  
- **Backend** → Django REST Framework (DRF)  
- **Database** → PostgreSQL (preferred) or SQLite  
- **Python** → 3.11+ recommended  

---

## 📂 Project Structure
finance_frontend/
│── finance_frontend.py # Reflex app entrypoint (contains app = rx.App())
│── state.py # Reflex state (transactions, goals, etc.)
│── pages/
│ └── index.py # Home dashboard UI
│ └── goals.py # Goals page
│ └── transactions.py # Transactions page
│── components/ # Reusable Reflex UI components
│── init.py
│── README.md

2️⃣ Run Reflex app
cd finance_frontend
reflex run


Your Reflex app will be live at:

Frontend → http://localhost:3000

Backend → http://0.0.0.0:8000

3️⃣ Run Django backend (in another terminal)
cd finance_backend
python manage.py runserver
