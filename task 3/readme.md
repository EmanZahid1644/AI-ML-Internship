
# ❤️ Task 3: Heart Disease Prediction

## 🚀 Objective
This project builds a Machine Learning classification model to predict whether a person is at risk of **heart disease** based on medical attributes.

---

## 📦 Dataset
Heart Disease UCI Dataset (Kaggle)

Includes medical features like:
- Age  
- Blood pressure  
- Cholesterol  
- Chest pain type  
- Heart rate  
- ECG results  

---

## 🛠️ Tools & Libraries

- 🐍 Python  
- 🐼 pandas  
- 📊 seaborn & matplotlib  
- 🤖 scikit-learn  

---

## 📥 Workflow

### 1️⃣ Data Cleaning
- Handle missing values  
- Remove inconsistencies  
- Convert categorical values  

---

### 2️⃣ Exploratory Data Analysis (EDA)
- Distribution plots 📊  
- Correlation heatmap 🔥  
- Class imbalance check ⚖️  

---

### 3️⃣ Feature Selection
Identify important medical features affecting heart disease.

---

### 4️⃣ Model Training
Models used:
- Logistic Regression  
- Decision Tree Classifier  

---

### 5️⃣ Model Evaluation

Metrics used:
- Accuracy Score  
- Confusion Matrix  
- ROC-AUC Curve  

```python
from sklearn.metrics import confusion_matrix, roc_curve, accuracy_score