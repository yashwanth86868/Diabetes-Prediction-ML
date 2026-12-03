
# 🩺 Diabetes Prediction ML Project

## 📌 Project Overview

The Diabetes Prediction ML project is a machine learning application that predicts the possibility of diabetes based on patient health information.

The project uses a **Logistic Regression classification model** to make predictions based on selected medical features.

It provides an interactive Streamlit frontend and a FastAPI backend for processing prediction requests.

The application is containerized using Docker and includes automated testing through GitHub Actions.

## 🎯 Project Objectives

- Predict diabetes using machine learning.
- Perform data preprocessing and feature scaling.
- Build a prediction API using FastAPI.
- Develop an interactive frontend using Streamlit.
- Test API functionality using Pytest.
- Containerize the application using Docker.
- Automate testing using GitHub Actions.

## 🛠️ Technologies Used

| Technology          | Purpose                    |
| ------------------- | -------------------------- |
| Python              | Programming language       |
| Pandas              | Data manipulation          |
| NumPy               | Numerical operations       |
| Scikit-learn        | Machine learning           |
| Logistic Regression | Classification model       |
| Pickle              | Model serialization        |
| FastAPI             | Backend API                |
| Streamlit           | Frontend application       |
| Pydantic            | API input validation       |
| Pytest              | Automated testing          |
| Docker              | Containerization           |
| Docker Compose      | Multi-container management |
| GitHub Actions      | CI automation              |

## 📊 Dataset Information

**Dataset:** Diabetes Prediction Dataset

The dataset contains the following features:

| Feature             | Description               |
| ------------------- | ------------------------- |
| Age                 | Patient age               |
| Hypertension        | Hypertension status       |
| Heart Disease       | Heart disease status      |
| BMI                 | Body Mass Index           |
| HbA1c Level         | HbA1c measurement         |
| Blood Glucose Level | Blood glucose measurement |
| Diabetes            | Target variable           |

The prediction application uses six numerical input features.

## 🤖 Machine Learning Workflow

1. Dataset loading
2. Data preprocessing
3. Exploratory Data Analysis
4. Feature selection
5. Feature scaling
6. Logistic Regression model training
7. Model evaluation
8. Model serialization using Pickle
9. FastAPI integration
10. Prediction through Streamlit

## 🏗️ Project Architecture

```text
                 USER
                   |
                   v
            STREAMLIT FRONTEND
                   |
                   v
              FASTAPI BACKEND
                   |
                   v
             INPUT VALIDATION
                   |
                   v
              FEATURE SCALING
                   |
                   v
          LOGISTIC REGRESSION MODEL
                   |
                   v
              PREDICTION
                   |
                   v
          RESULT TO STREAMLIT
```

## 📂 Project Structure

```text
Diabetes-Prediction-ML/
│
├── app.py
├── main.py
├── requirements.txt
│
├── final_model.pkl
├── scaler.pkl
│
├── Dockerfile.backend
├── Dockerfile.frontend
├── compose.yaml
│
├── tests/
│   ├── conftest.py
│   └── test_api.py
│
├── .github/
│   └── workflows/
│       └── python-tests.yml
│
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/yashwanth86868/Diabetes-Prediction-ML.git
```

### 2. Navigate to the project directory

```bash
cd Diabetes-Prediction-ML
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

## 🚀 Run the Application Locally

### Start FastAPI backend

```bash
uvicorn main:app --reload --port 8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

### Start Streamlit frontend

Open another terminal and run:

```bash
streamlit run app.py
```

## 🐳 Run Using Docker

Build and start the containers:

```bash
docker compose up --build
```

Application URLs:

| Component          | URL                        |
| ------------------ | -------------------------- |
| Streamlit Frontend | http://localhost:8502      |
| FastAPI Backend    | http://localhost:8001      |
| API Documentation  | http://localhost:8001/docs |

To stop the containers:

```bash
docker compose down
```

## 🧪 Testing

The project uses Pytest for automated API testing.

Run tests:

```bash
python -m pytest -v
```

Test coverage includes:

- Root API endpoint.
- Health check endpoint.
- Valid prediction requests.
- Invalid input validation.

**Test Result:** 4 tests passed.

## 🔄 CI/CD – GitHub Actions

GitHub Actions is configured to automatically run tests when code is pushed or a pull request is created.

The workflow includes:

1. Repository checkout.
2. Python environment setup.
3. Dependency installation.
4. Pytest execution.
5. Backend Docker image build.
6. Frontend Docker image build.

**CI Status:** Passing ✅

## 💡 Key Features

- Machine learning-based diabetes prediction.
- Interactive Streamlit interface.
- FastAPI prediction endpoint.
- Input validation.
- Model and scaler serialization.
- Automated API testing.
- Docker-based application execution.
- GitHub Actions CI pipeline.

## 🔮 Future Enhancements

- Improve model performance and evaluation.
- Add model monitoring.
- Implement prediction history.
- Add cloud deployment.
- Improve API security.
- Add more comprehensive test coverage.

## 👨‍💻 Author

**Yashwanth**

Aspiring AI/ML Engineer

GitHub: https://github.com/yashwanth86868

## ⚠️ Disclaimer

This project is developed for educational and demonstration purposes only. It is not intended to replace professional medical advice, diagnosis, or treatment.

---

⭐ If you find this project interesting, consider giving the repository a star!
