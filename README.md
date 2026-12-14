# Cancer Variant Prioritization & Classification

A machine learning classification project built on the **Cancer Variant Prioritization** dataset to classify genetic variants, complete with a trained model (`best_cancer_variant_model.pkl`) and an interactive Streamlit web application (`app.py`).

## Project Structure
- `Cancer_Variant_Classification/Cancer_Variant_Classification.ipynb` – Data exploration, preprocessing, model training, and evaluation
- `Cancer_Variant_Classification/best_cancer_variant_model.pkl` – Saved best-performing classification model
- `Cancer_Variant_Classification/cancer_variant_prioritization_dataset.csv` – Genomic variant dataset used for training and testing
- `Cancer_Variant_Classification/app.py` – Interactive Streamlit web application for variant classification
- `Screenshots/` – Demo screenshots of the running application

## App Demo
![App Demo 1](Screenshots/demo_1.png)
![App Demo 2](Screenshots/demo_2.png)

## How to Run Locally
1. Install dependencies:
   ```bash
   pip install streamlit pandas scikit-learn joblib
