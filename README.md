# AI-Based Phishing URL Detection Using Machine Learning

## 1. Project Overview

This project uses Machine Learning to detect whether a given URL is **Phishing** or **Legitimate**.

Phishing websites are created to steal sensitive information such as passwords, usernames, and banking details. This system analyzes URL patterns and predicts whether a URL is suspicious or legitimate.

The main goal is to improve phishing detection and help users avoid potentially harmful websites.

## 2. Objectives

- Detect phishing URLs using Machine Learning.
- Classify URLs as Phishing or Legitimate.
- Compare the performance of different ML models.
- Evaluate models using Accuracy, Precision, Recall, F1-Score, FPR, FNR, and ROC-AUC.
- Build a simple web application for URL detection.

## 3. Dataset

**Dataset:** PhiUSIIL Phishing URL Dataset

**Source:** UCI Machine Learning Repository

**Dataset Link:** https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+dataset

The dataset contains legitimate and phishing URLs.

**Target labels used in this project:**
- 0 = Legitimate
- 1 = Phishing

## 4. Technologies Used

- Python
- Google Colab
- Scikit-learn
- Pandas
- NumPy
- Matplotlib
- Seaborn
- TF-IDF
- Streamlit
- Joblib

## 5. Machine Learning Models

The following models are compared:

1. Decision Tree
2. Random Forest
3. Linear Support Vector Machine (SVM)

The best-performing model is selected based on evaluation results, with special attention to phishing recall and F1-score.

## 6. Project Methodology

The project follows these steps:

1. Dataset collection
2. Data preprocessing
3. Handling missing and empty URLs
4. Splitting data into training and testing sets
5. URL feature extraction using Character-Level TF-IDF
6. Training three Machine Learning models
7. Model evaluation and comparison
8. Saving the selected model
9. Developing a Streamlit web application

## 7. Evaluation Metrics

The models are evaluated using:

- Accuracy
- Precision
- Recall
- F1-Score
- False Positive Rate (FPR)
- False Negative Rate (FNR)
- ROC-AUC
- Detection Time

A confusion matrix is also generated for each model.

## 8. Project Structure

```text
Phishing-URL-Detection/
│
├── app.py
├── phishing_model.pkl
├── tfidf_vectorizer.pkl
├── model_comparison.csv
├── requirements.txt
├── README.md
└── notebooks/
    └── phishing_detection.ipynb
```

*Adjust this structure to match your actual GitHub files.*

## 9. Installation and Execution

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_LINK
```

### Step 2: Open the Project Folder

```bash
cd Phishing-URL-Detection
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Application

```bash
streamlit run app.py
```

### Step 5: Test a URL

Enter a URL into the application and click the **Detect URL** button.

The application displays the predicted result:
- Phishing
- Legitimate

## 10. Google Colab Notebook

**Project Implementation:** [Add your Google Colab notebook link here]

## 11. Limitations

- The system analyzes URL patterns only.
- It does not inspect email messages or website content.
- It does not open or verify the actual website.
- Predictions may not always be correct.
- It should not be considered a complete website security solution.

## 12. Future Improvements

- Add Deep Learning models.
- Include more phishing datasets.
- Extract additional URL features.
- Develop real-time phishing detection.
- Integrate the system with browser security tools.

## 13. Conclusion

This project demonstrates how Machine Learning can be used to identify phishing URLs. Three ML models are trained and compared using different evaluation metrics. The selected model is integrated into a Streamlit application to provide simple URL classification.

**Note:** This system is an educational prototype and should not be used as the only protection against phishing attacks.
