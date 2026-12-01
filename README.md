# Intelligent Diagnostic System

[![Tests](https://github.com/mehtasanyam216-svg/Intelligent-Diagnostic-System/actions/workflows/tests.yml/badge.svg)](https://github.com/mehtasanyam216-svg/Intelligent-Diagnostic-System/actions/workflows/tests.yml)
![Python](https://img.shields.io/badge/python-3.11-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-backend-009688)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-336791)
![Docker](https://img.shields.io/badge/Docker-compose-2496ED)

A backend-first clinical risk assistant. A **FastAPI** service serves two machine learning models (diabetes risk and brain tumor MRI classification), stores patients and their prediction history in **PostgreSQL**, and protects everything behind **JWT authentication with doctor/admin roles**. A **Streamlit** app sits on top as the user interface.

> **Disclaimer:** this is a learning project. Its predictions are not medical advice and must not be used for real clinical decisions.

## Screenshots

| Sign in | Patient results | API docs |
|---|---|---|
| ![Sign in](docs/images/login.png) | ![Results](docs/images/results.png) | ![Swagger](docs/images/swagger.png) |

## Features

- **Two ML models behind one REST API**
  - Diabetes risk: Random Forest on 8 patient vitals (75% accuracy), returns a risk percentage
  - Brain tumor MRI: MobileNetV2 transfer learning, 4 classes (Glioma, Meningioma, Pituitary, No Tumor), ~90% training accuracy
- **Authentication and roles:** JWT tokens, bcrypt password hashing, doctor and admin roles. A doctor can only see their own patients, and an admin can see all.
- **Patient records:** every prediction is saved against a patient, with a history endpoint.
- **Input validation:** Pydantic schemas reject bad input with structured errors (for example a negative glucose value returns `422`), and image uploads are type-checked.
- **PDF reports:** downloadable report for each diabetes check and MRI scan.
- **Containerized:** the API and PostgreSQL start together with one Docker Compose command.
- **Tested:** 17 pytest tests covering auth, access control, validation and both prediction endpoints, run automatically by GitHub Actions on every push.

## Architecture

```mermaid
flowchart LR
    U["Doctor / Admin"] --> F["Streamlit frontend"]
    F -->|"REST + JWT"| B["FastAPI backend"]
    B --> DB[("PostgreSQL")]
    B --> M1["Random Forest<br/>diabetes risk"]
    B --> M2["MobileNetV2<br/>brain MRI"]
```

The models are loaded once when the server starts, not on every request.

## Tech stack

| Area | Tools |
|---|---|
| Backend | Python, FastAPI, Pydantic, SQLAlchemy |
| Database | PostgreSQL (SQLite for local development without Docker) |
| Auth | JWT (PyJWT), bcrypt, role-based access control |
| ML | TensorFlow / Keras, scikit-learn |
| Frontend | Streamlit, fpdf2 |
| DevOps | Docker, Docker Compose, GitHub Actions |
| Testing | pytest, httpx |

## Quick start

You need Docker Desktop and Python 3.10 or newer.

**1. Start the backend and database**

```bash
cd backend
```

Create a file named `.env` in `backend/` (it is git-ignored):

```
POSTGRES_PASSWORD=choose-a-password
SECRET_KEY=paste-a-long-random-string
```

Generate a secret key with `python -c "import secrets; print(secrets.token_hex(32))"`, then:

```bash
docker compose up --build
```

The API is now at <http://127.0.0.1:8000>, and interactive docs are at <http://127.0.0.1:8000/docs>. The first build takes a few minutes because TensorFlow is large.

**2. Start the frontend** (in a second terminal)

```bash
cd frontend
pip install -r requirements.txt
streamlit run app.py
```

Open <http://localhost:8501>. On a fresh install, **the first account you create becomes the admin**, and later accounts are doctors.

## API overview

| Method | Endpoint | Access | Purpose |
|---|---|---|---|
| POST | `/auth/register` | public | Create an account |
| POST | `/auth/login` | public | Get a JWT token |
| GET | `/auth/me` | logged in | Current user |
| GET | `/admin/users` | admin | List all users |
| POST | `/patients` | logged in | Add a patient |
| GET | `/patients` | logged in | List your patients (admin: all) |
| GET | `/patients/{id}/predictions` | owner or admin | Prediction history |
| POST | `/predict/diabetes?patient_id=` | logged in | Diabetes risk from vitals |
| POST | `/predict/brain-tumor?patient_id=` | logged in | Classify an uploaded MRI image |
| GET | `/health` | public | Health check |

`patient_id` is optional on the predict endpoints. When it is given, the result is saved to that patient's history.

## Running the tests

```bash
cd backend
pip install -r requirements.txt -r requirements-dev.txt
pytest -v
```

Tests run against a throwaway SQLite database, so they never touch real data.

## Project structure

```
.
├── backend/                 FastAPI service
│   ├── main.py              endpoints and model loading
│   ├── database.py          engine and sessions
│   ├── models.py            users, patients, predictions tables
│   ├── security.py          hashing, JWT, role checks
│   ├── models/              trained model files
│   ├── tests/               pytest suite
│   ├── Dockerfile
│   └── docker-compose.yml   API + PostgreSQL
├── frontend/                Streamlit app
├── Diabetes-Diagnosis/      original standalone diabetes app and training code
├── Brain-Tumor-Detection/   original standalone brain tumor app
└── .github/workflows/       CI that runs the tests
```

## About the models

### Diabetes risk (tabular)

- **Data:** Pima Indians Diabetes Database, 768 patient records with 8 physiological vitals.
- **Algorithm:** Random Forest classifier, about 75% accuracy. It suits small tabular datasets because it resists overfitting and handles non-linear relationships without extra work.
- **Preprocessing:** invalid zero values are handled with median imputation.
- **Output:** a prediction plus a risk confidence percentage.

### Brain tumor MRI (vision)

- **Data:** Kaggle brain MRI dataset, about 3,200 images in 4 classes: Glioma, Meningioma, Pituitary, No Tumor.
- **Algorithm:** MobileNetV2 CNN, about 90% training accuracy. That figure is training accuracy, not a held-out test result, so treat it as a rough indicator.
- **Training:** transfer learning with the base layers frozen, then fine-tuning of the top 20 layers to specialize on MRI textures.
- **Inference:** images are resized to 224x224, normalized, and given a batch dimension before prediction.
- **Loading:** the model structure is rebuilt in code and the saved weights are loaded into it, which avoids Keras metadata version conflicts when the file is opened on a different setup.

## Original standalone apps

Before the backend existed, each model had its own Streamlit dashboard. They are kept in the repo and still run on their own:

```bash
cd Diabetes-Diagnosis
streamlit run app.py
```

```bash
cd Brain-Tumor-Detection
streamlit run app.py
```

These versions have no login and save nothing. The `backend/` and `frontend/` folders are the full system.

## Limitations

- Not deployed anywhere. The models need TensorFlow, which does not fit on free hosting tiers, so the project is meant to be run locally with Docker.
- Tables are created at startup with SQLAlchemy. There is no migration tool yet.
- Tokens expire after 60 minutes, and there is no refresh flow.
- Predictions are for learning and demonstration only.

## Author

**Sanyam Kumar**, B.Tech Information Technology, Maharaja Surajmal Institute of Technology.
[GitHub](https://github.com/mehtasanyam216-svg)
