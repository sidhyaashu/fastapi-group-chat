# 📘 User Guide – FastAPI + React Realtime Chat App

## 📖 Introduction

This project is a **simple group chat application** built with modern web technologies:

* **Frontend** → React (with Vite + Tailwind CSS)
* **Backend** → FastAPI with WebSockets
* **Database** → SQLite with SQLModel

It demonstrates how to build a **production-ready full-stack chat app** that supports **real-time, multi-client communication**.

### 🎯 Why is this important?

* Learn how **WebSockets** enable real-time communication in modern apps.
* Understand **multi-client broadcasting** (all connected users see messages instantly).
* Practice **modular FastAPI project structure** (core, db, services, etc.).
* Gain experience in **React state management** for chat interfaces.
* Build a foundation for advanced apps (collaboration tools, games, real-time dashboards).

---

## ⚙️ Prerequisites

Make sure you have installed:

* [Python 3.10+](https://www.python.org/downloads/)
* [Node.js (LTS)](https://nodejs.org/en/download)
* [Git](https://git-scm.com/)

---

## 🚀 Project Setup

### 1️⃣ Clone the repository

```bash
git clone https://github.com/sidhyaashu/fastapi-group-chat.git
cd fastapi-group-chat
```

---

### 2️⃣ Backend Setup (FastAPI)

1. Create a virtual environment:

   ```bash
   python -m venv venv
   source venv/bin/activate   # Linux / Mac
   venv\Scripts\activate      # Windows
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Install WebSocket support:

   ```bash
   pip install "uvicorn[standard]"
   ```

4. Create `.env` file in the backend folder:

   ```ini
   # --- App ---
   APP_NAME=FastAPI Chat App
   APP_VERSION=0.1.0

   # --- Server ---
   HOST=0.0.0.0
   PORT=8000
   RELOAD=true

   # --- Database ---
   DATABASE_URL=sqlite:///./chat.db

   # --- CORS ---
   BACKEND_CORS_ORIGINS=["http://localhost:5173", "http://127.0.0.1:5173"]
   ```

5. Run the backend:

   ```bash
   uvicorn app.main:app --reload
   ```

👉 Backend will start at: **[http://localhost:8000](http://localhost:8000)**

---

### 3️⃣ Frontend Setup (React)

1. Go to frontend folder:

   ```bash
   cd frontend
   ```

2. Install dependencies:

   ```bash
   npm install
   ```

3. Start development server:

   ```bash
   npm run dev
   ```

👉 Frontend will start at: **[http://localhost:5173](http://localhost:5173)**

---

## 💬 Using the Chat App

1. Open **[http://localhost:5173](http://localhost:5173)** in two different browsers or tabs.
2. Type a message in one window → instantly appears in both windows.
3. All messages are also **stored in SQLite database** (`chat.db`).

---

## 🛠️ Features Implemented

* ✅ Real-time **group chat** using WebSockets
* ✅ Multi-client message broadcasting
* ✅ SQLite database integration
* ✅ Modular FastAPI project structure
* ✅ React frontend with live updates

---

## 📈 Next Steps / Possible Improvements

* Add **user authentication** (login/register)
* Show **chat history** from DB on page load
* Add **usernames** instead of "Anonymous"
* Deploy on **Docker** for production
* Use **PostgreSQL** in place of SQLite

---

## 🏆 Importance of This Project

This project is **more than just a chat app**. It teaches you:

* How **backend and frontend interact in real time**
* How to **manage multiple client connections** safely
* How to use **WebSockets in FastAPI** (a real-world skill)
* How to build **scalable, modular codebases**

👉 These concepts apply not just to chat apps but also to:

* **Multiplayer games**
* **Collaboration apps** (Docs, Whiteboards, Notion-like tools)
* **Live dashboards** (Finance, IoT, Monitoring)