# MovieIQ - Predictive Analytics on Film Success
![Python](https://img.shields.io/badge/Python-3.12-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Random%20Forest-green)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)

## Project Overview

MovieIQ is an end-to-end Machine Learning and Data Analytics project developed to predict whether a movie is likely to be successful based on its characteristics.

The project combines data preprocessing, exploratory data analysis, statistical testing, feature engineering, machine learning, and an interactive Streamlit dashboard to provide meaningful insights into movie performance.

---

## Problem Statement

Movie production involves significant financial investment, making it difficult for production companies to estimate whether a movie will become successful.

The objective of this project is to analyze historical movie data and build a machine learning model that predicts movie success using important movie attributes.

---

## Objectives

- Perform data cleaning and preprocessing.
- Analyze movie data using Exploratory Data Analysis (EDA).
- Perform statistical hypothesis testing.
- Build a machine learning model for movie success prediction.
- Develop an interactive Streamlit dashboard.
- Visualize important insights for decision-making.

---

## Dataset

The dataset contains information about **2,000 movies** with features including:

- Budget
- Revenue
- Popularity
- Runtime
- Vote Average
- Genres

### Target Variable

**Success**

A movie is considered successful if:

```
Revenue > Budget
```

Otherwise, it is considered unsuccessful.

---

## Project Workflow

1. Data Collection
2. Data Understanding
3. Data Cleaning
4. Feature Engineering
5. Exploratory Data Analysis
6. Statistical Analysis
7. Machine Learning Model Development
8. Model Evaluation
9. Streamlit Dashboard Development
10. Deployment

---

## Exploratory Data Analysis

The project includes the following analyses:

- Dataset Overview
- Missing Value Analysis
- Duplicate Record Analysis
- Budget vs Revenue Analysis
- Success Distribution
- Genre Distribution
- Popularity Analysis
- Runtime Analysis
- Vote Average Analysis
- Correlation Heatmap

---

## Statistical Analysis

### Independent T-Test

The Independent T-Test was performed to determine whether popularity differs significantly between successful and unsuccessful movies.

### Result

- T Statistic : **2.0647**
- P Value : **0.0391**

Since the p-value is less than 0.05, the null hypothesis is rejected.

This indicates that popularity has a statistically significant relationship with movie success.

---

## Machine Learning

### Algorithm Used

Random Forest Classifier

### Features Used

- Budget
- Popularity
- Runtime
- Vote Average
- Genre

### Target Variable

Success

---

## Model Performance

**Accuracy**

```
79.5%
```

The model was evaluated using:

- Accuracy
- Classification Report
- Confusion Matrix
- Feature Importance

---

## Streamlit Dashboard

The application includes the following pages:

### Home

- Project Overview
- Dataset Summary
- KPI Cards

### Exploratory Data Analysis

- Budget vs Revenue
- Genre Distribution
- Success Distribution
- Correlation Heatmap
- Interactive Filters

### Prediction

Users can enter:

- Budget
- Popularity
- Runtime
- Vote Average
- Genre

The application predicts whether the movie is likely to be successful and displays the prediction confidence.

### Model Performance

Displays:

- Accuracy
- Classification Report
- Confusion Matrix
- Feature Importance

### About

Contains project description, technologies used, methodology, and developer information.

---

## Technologies Used

### Programming Language

- Python

### Libraries

- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Scikit-learn
- Joblib
- Streamlit

### Tools

- Jupyter Notebook
- Visual Studio Code
- Git
- GitHub
- Streamlit Community Cloud

---

## Project Structure

```
MovieIQ
│
├── app
│   ├── MovieIQ.py
│   ├── pages
│   │   ├── 1_🏠_Home.py
│   │   ├── 2_📊_EDA.py
│   │   ├── 3_🤖_Prediction.py
│   │   ├── 4_ℹ️_About.py
│   │   └── 5_📈_Model_Performance.py
│   │
│   ├── assets
│   ├── style.css
│   └── utils.py
│
├── data
│   ├── movies.csv
│   ├── classification_report.csv
│   ├── confusion_matrix.csv
│   └── feature_importance.csv
│
├── models
│   ├── random_forest.pkl
│   └── label_encoder.pkl
│
├── notebooks
│   └── MovieIQ_EDA.ipynb
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Installation

### Clone the Repository

```bash
git clone https://github.com/ManojP389/MovieIQ.git
```

### Navigate to the Project Folder

```bash
cd MovieIQ
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Application

```bash
streamlit run app/MovieIQ.py
```

---

## Dashboard

The dashboard provides:

- Interactive visualizations
- Dataset exploration
- Movie success prediction
- Model evaluation metrics
- User-friendly interface

---

## Future Enhancements

- Movie Recommendation System
- Deep Learning Models
- Real-time Movie API Integration
- Advanced Business Intelligence Dashboard
- Cloud Deployment with Docker
- Enhanced Interactive Visualizations

---

## Developer

**P. Manoj Kumar**

Bachelor of Technology (Computer Science & Engineering)

### Technical Skills

- Python
- SQL
- Power BI
- Machine Learning
- Data Analytics
- Business Intelligence

GitHub: https://github.com/ManojP389

LinkedIn: *(https://www.linkedin.com/in/manojjp/)*

---

## License

This project is developed for educational and portfolio purposes.
