# 🌸 Iris Classification Project

This project trains and evaluates a **Machine Learning model** to classify Iris flowers into three species:
- **Setosa**
- **Versicolor**
- **Virginica**

The dataset used is the classic [Iris dataset](https://archive.ics.uci.edu/ml/datasets/iris), widely used for testing classification algorithms.

---

## 📂 Project Structure
```

iris-classification/
│── data/
│   ├── iris\_standard.csv       # Clean dataset
│   └── iris\_model.pkl          # Saved trained model
│
│── src/
│   ├── train.py                # Train & save model
│   └── evaluate.py             # Evaluate model with plots
│
│── requirements.txt            # Python dependencies
│── README.md                   # Project documentation

````

---

## 🚀 How to Run

### 1️⃣ Install dependencies
```bash
pip install -r requirements.txt
````

### 2️⃣ Train the model

```bash
python src/train.py
```

This will:

* Train a **RandomForestClassifier**
* Save dataset as `iris_standard.csv`
* Save trained model as `iris_model.pkl`

### 3️⃣ Evaluate the model

```bash
python src/evaluate.py
```

This will:

* Print accuracy and classification report
* Plot confusion matrix heatmap
* Plot feature importance

---

## 📊 Results

* **Accuracy:** \~95–100% (RandomForestClassifier)
* **Visualization:**

  * Confusion Matrix ✅
  * Feature Importance ✅

Example Confusion Matrix:

```
           Predicted
           Setosa Versicolor Virginica
Actual
Setosa        ✔️
Versicolor    ✔️
Virginica     ✔️
```

---

## 🛠️ Dependencies

* pandas
* scikit-learn
* matplotlib
* seaborn
* joblib

---

## ✨ Future Improvements

* Add more ML models (SVM, Logistic Regression, Gradient Boosting)
* Deploy as a web app using **Streamlit** or **Flask**
* Interactive Jupyter notebook for experimentation

---

👨‍💻 **Author:** *Your Name*
📌 *B.Tech CSE AI/ML Student Project*




