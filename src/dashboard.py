import streamlit as st
import matplotlib.pyplot as plt
from sklearn.metrics import ConfusionMatrixDisplay
import os
from model import df, models_metrics, get_all_models_metrics

def print_metrics(metrics):
    st.write(f"Accuracy: {metrics[0]:.2f}")
    st.write(f"Precision: {metrics[1]:.2f}")
    st.write(f"Recall: {metrics[2]:.2f}")
    st.write(f"F1 Score: {metrics[3]:.2f}")
    
def display_confusion_matrix(cm, model_name):
    base_dir = os.path.dirname(os.path.abspath(__file__))
    path= os.path.join(base_dir, f"../data/confusion_matrix_{model_name}.png")
    fig, ax = plt.subplots(figsize=(6, 6))
    disp = ConfusionMatrixDisplay(confusion_matrix=models_metrics[model_name][4], display_labels=['Non-Fraudulent', 'Fraudulent'])
    disp.plot(ax=ax, cmap=plt.cm.Blues)
    plt.title(f"Confusion Matrix - {model_name}")
    plt.savefig(path)
    st.pyplot(fig, width=1000)
    
st.set_page_config(page_title="Ethereum Fraud Detection Dashboard", page_icon=":bar_chart:", layout="wide")
st.header("Ethereum Fraud Detection Dashboard")
st.subheader("This dashboard provides insights into Ethereum transactions and the performance of various machine learning models in detecting fraudulent activities.\n The dataset \
    used for this analysis contains information about Ethereum transactions, including transaction values, addresses involved, and ERC20 token transfers.\n\
    The machine learning models have been trained to classify transactions as either legitimate or fraudulent based on these features. The models used\
    are Dummy Classifier, XGBoost, Decision Tree, Random Forest, and Support Vector Classifier. The performance of these models is evaluated using accuracy, F1 score, and confusion matrix metrics.")

st.header("Basic Statistics of the Dataset")
st.dataframe(df.describe(), width='stretch')

st.header("Model Performance Metrics")
options = ["Dummy Classifier", "Logistic Regression", "Decision Tree Classifier", "Random Forest Classifier", "Support Vector Machine", "XGBoost Classifier", "All models"]
selected_model = st.selectbox("Select a model to view its performance metrics:", options)
if selected_model == "All models":
    st.write(get_all_models_metrics())
else:
    metrics = models_metrics[selected_model]
    print_metrics(metrics)
    display_confusion_matrix(metrics[4], selected_model)  # Display confusion matrix


