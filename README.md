# Fraud Detection Machine Learning Project

This project is a Machine Learning application designed to detect fraudulent financial transactions. It provides a complete pipeline from data analysis and model training to a deployable web-based user interface.

## Project Structure

- **`AIML Dataset.csv`**: A dataset containing historical financial transaction data used to train the model. [Link to Dataset](https://www.kaggle.com/datasets/amanalisiddiqui/fraud-detection-dataset?resource=download)
- **`analysis_model.ipynb`**: A Jupyter Notebook used for exploratory data analysis (EDA), data preprocessing, and training the machine learning model.
- **`fraud_detection_model.pkl`**: The serialized (pickled) machine learning pipeline/model. This file allows the application to make predictions without needing to retrain the model every time it runs.
- **`fraud_detection.py`**: The Streamlit web application. It provides an interactive UI for users to input transaction details and receive instant fraud predictions using the trained model.

## Features

The Streamlit web app allows users to input the following transaction details:
- **Transaction Type** (PAYMENT, TRANSFER, CASH_OUT, DEBIT, CASH_IN)
- **Amount**
- **Sender's Old and New Balance**
- **Receiver's Old and New Balance**

Based on these inputs, the model will output a prediction indicating whether the transaction is safe or potentially fraudulent.

## Requirements

To run this project, you will need Python installed along with the following libraries:

```bash
pip install pandas streamlit joblib scikit-learn
```
*(Note: Ensure you have `jupyter` installed if you wish to run the `analysis_model.ipynb` notebook).*

## How to Run

1. **Clone the repository** (or navigate to the project directory):
   ```bash
   cd "path/to/Data Science Project"
   ```

2. **Run the Streamlit App**:
   Execute the following command in your terminal:
   ```bash
   streamlit run fraud_detection.py
   ```

3. **Interact with the App**:
   The terminal will provide a local URL (usually `http://localhost:8501`). Open this link in your web browser to use the fraud detection application.

## Model Training (Optional)

If you wish to retrain the model or explore the data:
1. Open `analysis_model.ipynb` using Jupyter Notebook or JupyterLab.
2. Run the cells to process `AIML Dataset.csv` and train the model.
3. The notebook should save a new `fraud_detection_model.pkl` file, which will automatically be picked up by the Streamlit app.
