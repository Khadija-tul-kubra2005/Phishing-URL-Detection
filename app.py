
import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.metrics import confusion_matrix, roc_curve

# -------------------------------
# 1. LOAD SAVED FILES
# -------------------------------

models = joblib.load("all_models.pkl")
tfidf = joblib.load("tfidf_vectorizer.pkl")
evaluation_data = joblib.load("evaluation_data.pkl")
results = pd.read_csv("model_comparison.csv")

# Select the best model using F1-score
best_row = results.sort_values(
    "F1-Score", ascending=False
).iloc[0]

best_model_name = best_row["Model"]
best_model = models[best_model_name]

# -------------------------------
# 2. PAGE SETTINGS
# -------------------------------

st.set_page_config(
    page_title="AI Phishing URL Detection",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ AI-Based Phishing URL Detection")
st.write(
    "A Machine Learning system that classifies URLs "
    "as Phishing or Legitimate."
)

st.divider()

# -------------------------------
# 3. MODEL OVERVIEW
# -------------------------------

st.header("1. Machine Learning Models")

st.write(f"**Total models trained:** {len(models)}")

col1, col2, col3 = st.columns(3)

model_names = list(models.keys())
columns = [col1, col2, col3]

for column, name in zip(columns, model_names):
    column.metric("Model", name)

st.success(f"Best-performing model: {best_model_name}")

st.caption(
    "The best model is selected using the highest F1-score "
    "on the test dataset."
)

st.divider()

# -------------------------------
# 4. MODEL COMPARISON TABLE
# -------------------------------

st.header("2. Results of All Models")

st.dataframe(
    results.round(4),
    use_container_width=True,
    hide_index=True
)

st.divider()

# -------------------------------
# 5. PERFORMANCE GRAPHS
# -------------------------------

st.header("3. Model Performance Comparison")

performance_metrics = [
    "Accuracy",
    "Precision",
    "Recall",
    "F1-Score"
]

st.subheader("Accuracy, Precision, Recall and F1-score")

performance_chart = results.set_index("Model")[
    performance_metrics
]

st.bar_chart(performance_chart)

st.subheader("False Positive Rate and False Negative Rate")

error_chart = results.set_index("Model")[["FPR", "FNR"]]
st.bar_chart(error_chart)

st.subheader("ROC-AUC Comparison")

roc_chart = results.set_index("Model")[["ROC-AUC"]]
st.bar_chart(roc_chart)

st.subheader("Detection Time Comparison (ms per URL)")

time_chart = results.set_index("Model")[
    ["Detection Time (ms/URL)"]
]
st.bar_chart(time_chart)

st.divider()

# -------------------------------
# 6. CONFUSION MATRICES
# -------------------------------

st.header("4. Confusion Matrix of Each Model")

st.write(
    "A confusion matrix shows correct and incorrect "
    "predictions for phishing and legitimate URLs."
)

matrix_columns = st.columns(len(models))

for column, (name, data) in zip(
    matrix_columns, evaluation_data.items()
):

    cm = confusion_matrix(
        data["y_true"],
        data["predictions"],
        labels=[0, 1]
    )

    fig, ax = plt.subplots(figsize=(4, 3))

    sns.heatmap(
        cm,
        annot=True,
        fmt="d",
        cmap="Blues",
        xticklabels=["Legitimate", "Phishing"],
        yticklabels=["Legitimate", "Phishing"],
        ax=ax
    )

    ax.set_title(name)
    ax.set_xlabel("Predicted")
    ax.set_ylabel("Actual")

    column.pyplot(fig)
    plt.close(fig)

st.divider()

# -------------------------------
# 7. ROC CURVE COMPARISON
# -------------------------------

st.header("5. ROC Curve Comparison")

fig, ax = plt.subplots(figsize=(8, 5))

for name, data in evaluation_data.items():

    fpr, tpr, thresholds = roc_curve(
        data["y_true"],
        data["scores"]
    )

    ax.plot(fpr, tpr, label=name)

ax.plot([0, 1], [0, 1], linestyle="--", label="Random Classifier")

ax.set_xlabel("False Positive Rate")
ax.set_ylabel("True Positive Rate")
ax.set_title("ROC Curves of All Models")
ax.legend()
ax.grid(True)

st.pyplot(fig)
plt.close(fig)

st.divider()

# -------------------------------
# 8. TEST A URL
# -------------------------------

st.header("6. Test Your URL")

st.write(
    f"The system uses the best model: **{best_model_name}**"
)

url = st.text_input(
    "Enter a URL:",
    placeholder="https://example.com"
)

if st.button("Detect URL"):

    if url.strip() == "":
        st.warning("Please enter a URL.")

    else:
        transformed_url = tfidf.transform([url.strip()])
        prediction = best_model.predict(transformed_url)[0]

        if prediction == 1:
            st.error("⚠️ PHISHING URL DETECTED")
            st.write(
                "Warning: This URL has been classified as phishing. "
                "Avoid opening it and report it for review."
            )

        else:
            st.success("✅ URL CLASSIFIED AS LEGITIMATE")
            st.write(
                "The model classified this URL as legitimate. "
                "This does not guarantee that the website is safe."
            )

st.divider()

# -------------------------------
# 9. PROJECT METHODOLOGY
# -------------------------------

st.header("7. Steps Used in This Project")

steps = [
    ("Step 1: Dataset Collection",
     "Collected the PhiUSIIL Phishing URL Dataset from UCI Repository."),

    ("Step 2: Data Preprocessing",
     "Removed missing or empty URLs and prepared the phishing labels."),

    ("Step 3: Train-Test Split",
     "Divided the dataset into 80% training data and 20% testing data."),

    ("Step 4: Feature Extraction",
     "Used character-level TF-IDF with character n-grams to convert URLs into numerical features."),

    ("Step 5: Model Training",
     "Trained Decision Tree, Random Forest and Linear SVM models."),

    ("Step 6: Model Evaluation",
     "Compared Accuracy, Precision, Recall, F1-score, FPR, FNR, ROC-AUC and detection time."),

    ("Step 7: Model Selection",
     "Selected the model with the highest F1-score for URL prediction."),

    ("Step 8: User Interface",
     "Created a Streamlit dashboard to display results and classify user-entered URLs.")
]

for title, description in steps:
    with st.expander(title):
        st.write(description)

st.divider()

st.caption(
    "Academic project demonstration. This is a URL-pattern "
    "classification model, not a live website scanner or a "
    "guaranteed phishing protection service."
)
