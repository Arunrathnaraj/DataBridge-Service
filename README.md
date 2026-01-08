# 🚀 Python Backend Engineer – Take Home Assessment

## 📌 Problem Understanding & Assumptions

### 🔍 Interpretation of the Requirements
The objective of this assessment is to design and implement a robust REST API using **FastAPI** and **PostgreSQL**.
The service must:
- Expose exactly **four REST endpoints** (POST, GET, PUT, DELETE)
- Persist and manage state using a relational database
- Integrate with at least one **external API**
- Enforce strict request and response validation
- Demonstrate clean architecture, resilience, and testing practices

The API acts as a bridge between a local database and an external data provider, reflecting real-world backend engineering scenarios.

---

### 💡 Use Case Chosen
**GitHub Profile Manager API**

This API fetches public GitHub user information from the **GitHub Public API** and stores selected profile details in a PostgreSQL database.
Clients can create, retrieve, update, and delete GitHub profiles through RESTful endpoints.

---

### ✅ Assumptions (Mandatory)
1. External API availability is assumed with graceful failure handling.
2. No authentication is required.
3. GitHub API response structure is stable.
4. Each username maps to one profile.
5. Domain selection was developer-defined.

---

## 🏗 Design Decisions

### 🗄 Database Schema
Table: `githubprofile`

| Column | Type | Description |
|------|------|------------|
| id | Integer | Primary key |
| username | String | GitHub username |
| name | String | Display name |
| public_repos | Integer | Public repository count |

---

### 📁 Project Structure
```
app/
├── api/
├── core/
├── db/
├── models/
├── schemas/
├── services/
└── main.py

tests/
└── test_api.py
```

Architecture: Layered / Clean Architecture

---

### ✅ Validation Logic
- Pydantic request & response models
- Database constraints

---

### 🌐 External API Design
- GitHub Public API
- Async HTTP calls using httpx
- Timeout and error handling

---

## 🔄 Solution Approach
1. POST: Fetch GitHub data → Save to DB
2. GET: Retrieve from DB
3. PUT: Update DB record
4. DELETE: Remove DB record

---

## 🚨 Error Handling Strategy
- 422 for validation errors
- 404 for missing resources
- Graceful handling of external API failures

---

## ▶️ How to Run the Project

### Setup
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Environment Variables
```env
DATABASE_URL=postgresql://user:password@localhost:5432/githubdb
```

### Run
```bash
uvicorn app.main:app --reload
```

Swagger UI:
http://localhost:8000/docs

---

## ▶️ How to Run with Docker 
```bash
docker-compose up --build
```
Then open:

Swagger UI 👉 http://localhost:8000/docs

---

## 🧪 Testing
```bash
pytest
```

---

## 🎯 Conclusion
This solution fulfills all assessment requirements with clean code, documentation, and design.
