# 📚 EduTrack AI – Student Performance Predictor

## 1. Introduction

EduTrack AI is a Machine Learning-based Student Performance Predictor developed using Python and Streamlit.

The project aims to estimate a student's final academic grade based on previous examination marks and other academic information.

It provides performance visualizations and suggestions to help students identify areas that may require additional attention.

## 2. Objectives

- Predict students' final academic grades using Machine Learning.
- Analyze previous examination performance.
- Identify possible academic difficulties.
- Provide suggestions for improving academic performance.
- Present prediction results through a simple and interactive interface.

## 3. Features

- **Grade Prediction:** Estimates the final grade (G3) using a trained Machine Learning model.
- **Marks Conversion:** Converts examination marks into a scale of 20.
- **Performance Visualization:** Displays previous marks and predicted grades using a bar chart.
- **Academic Suggestions:** Provides suggestions based on examination marks, study time, previous failures and absences.
- **Performance Warning:** Displays an academic warning when the predicted grade is below the reference passing mark.

## 4. Technologies Used

- Python
- Streamlit
- Pandas
- Scikit-learn
- Joblib
- Random Forest Regression

## 5. Machine Learning Methodology

The project uses a Random Forest Regressor to estimate students' final grades.

### Input Features

The current application uses five input features:

1. G1 – First examination grade
2. G2 – Second examination grade
3. Studytime – Weekly study time
4. Failures – Number of previous class failures
5. Absences – Number of school absences

### Target Variable

G3 – Final examination grade.

### Model Training

The training script (`train_simple_model.py`) performs the following steps:

1. Loads the student mathematics dataset.
2. Selects the required input features.
3. Divides the dataset into training and testing sets.
4. Trains a Random Forest Regression model.
5. Evaluates the model using MAE, RMSE and R² score.
6. Saves the trained model using Joblib.

## 6. Project Structure

```text
EduTrack_AI/
│
├── dataset/
│   └── student-mat.csv
│
├── models/
│   ├── model1_early_prediction.pkl
│   ├── model2_updated_prediction.pkl
│   ├── model3_academic_prediction.pkl
│   └── model_simple.pkl
│
├── main.py
├── train_simple_model.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 7. Installation and Execution

### Step 1: Clone the repository

```bash
git clone https://github.com/810Nidhi/EduTrack_AI.git
```

### Step 2: Open the project directory

```bash
cd EduTrack_AI
```

### Step 3: Install the required libraries

```bash
pip install -r requirements.txt
```

### Step 4: Run the application

```bash
streamlit run main.py
```

The application will open in your web browser.

## 8. Applications of the Project

- Academic performance estimation.
- Identifying students who may need additional academic support.
- Understanding the relationship between previous grades and final performance.
- Encouraging regular study habits.

## 9. Limitations

- Predictions are estimates and cannot guarantee actual examination results.
- Model predictions depend on the dataset used for training.
- Academic performance may be influenced by several factors not included in the model.
- The project is intended for educational purposes.

## 10. Conclusion

EduTrack AI demonstrates how Machine Learning can be applied to educational data to estimate student performance.

The project combines data analysis, predictive modelling and visualization to present academic information in an understandable manner.

---

**Project:** EduTrack AI – Student Performance Predictor  
**Repository:** https://github.com/810Nidhi/EduTrack_AI