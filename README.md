# 🚀 FastAPI Project Template

A **production-ready FastAPI template** designed to help you kickstart your next project quickly and confidently.  
This template includes modern Python tooling, structured project organization, and best practices out of the box.

---

## ✨ Features

- ⚡ **FastAPI** – Blazing fast, high-performance API framework.
- 🐳 **Docker-Ready** – Pre-configured Docker setup for easy deployment.
- 🧪 **Testing Setup** – Built-in pytest configuration for smooth testing.
- 🔑 **Authentication Boilerplate** – JWT-based authentication (optional).
- 📦 **Dependency Management** – Managed with `uv` (or `pip`), includes a lock file for reproducible builds.
- 🗂 **Scalable Project Structure** – Easy to extend for larger teams or microservices.
- 🗄️ **Repository Pattern** – For data access abstraction, separation of concerns, and improved maintainability.
- 📜 **Pre-configured Linting & Formatting** – `ruff`, `black`, and `isort` included.
- ⚙️ **Environment Management** – `.env` file support via `pydantic-settings`.

---

## 🚀 Quick Start

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/<your-username>/<your-repo-name>.git
cd <your-repo-name>
```

### 2️⃣ Set Up Environment

```shell
cp .env.example .env
```

### 3️⃣ Install Dependencies

```shell
uv sync
```

### 4️⃣ Run the Application
```shell
uv run gunicorn src.main:app --worker-class uvicorn.workers.UvicornWorker --bind=0.0.0.0:8000
```