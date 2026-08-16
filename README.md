# Student Performance Prediction

A beginner-friendly Machine Learning project that predicts whether a student is likely to **Pass or Fail** based on student-related academic and demographic features.

##  Project Overview

This project uses a **Decision Tree Classifier** to predict student performance.

The machine learning model is integrated with a **FastAPI backend** and a **Streamlit frontend**, allowing users to enter student information and receive a prediction through a simple web interface.

##  Machine Learning Model

* **Algorithm:** Decision Tree Classifier
* **Preprocessing:** Scikit-learn Pipeline
* **Target:** Student Pass/Fail
* **Accuracy:** **78.46%**

The model was trained using student performance data and evaluated on a test dataset.

##  Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* FastAPI
* Uvicorn
* Streamlit
* Requests
* Joblib

## 📁 Project Structure

```text
Student_performance/
│
├── backend/
│   ├── main.py
│   ├── model.pkl
│   └── ...
│
├── frontend/
│   ├── app.py
│   └── ...
│
├── requirements.txt
└── README.md
```

## ▶️ How to Run

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Student_performance
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the FastAPI backend

From the project folder:

```bash
uvicorn backend.main:app --reload
```

### 5. Start the Streamlit frontend

Open another terminal, activate the virtual environment, and run:

```bash
streamlit run frontend/app.py
```

The Streamlit application will then open in your browser.

## 📊 Model Performance

The Decision Tree model achieved an accuracy of:

**78.46%**

Accuracy alone does not completely describe a classification model's performance, so additional evaluation metrics can be added in future improvements.

## 🔮 Future Improvements

* Improve model performance through feature engineering and hyperparameter tuning
* Add additional model comparison
* Add more evaluation metrics
* Improve the user interface
* Deploy the application online

## 👨‍💻 Project

This project was created as a hands-on introduction to **Machine Learning, FastAPI, and Streamlit**.
