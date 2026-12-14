
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="Cancer Variant Classification",
    page_icon="🧬",
    layout="centered"
)

# Load trained model
MODEL_PATH = Path(__file__).parent / "best_cancer_variant_model.pkl"

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

try:
    model = load_model()
except FileNotFoundError:
    st.error("Model file not found. Keep the PKL file beside app.py.")
    st.stop()

# Application title
st.title("🧬 Cancer Variant Classification System")

st.write(
    "Enter genetic variant information to predict "
    "its clinical significance category."
)

st.info(
    "Educational machine-learning demonstration only. "
    "Predictions are not clinical diagnoses or medical advice."
)

# Input form
with st.form("variant_form"):

    st.subheader("Genetic Variant Information")

    col1, col2 = st.columns(2)

    with col1:
        chromosome = st.selectbox(
            "Chromosome",
            [str(i) for i in range(1, 23)]
        )

        position = st.number_input(
            "Position",
            min_value=8982,
            max_value=199991004,
            value=1000000
        )

        gene = st.selectbox(
            "Gene",
            [
                "ALK", "APC", "BRAF", "BRCA1", "BRCA2",
                "CDKN2A", "EGFR", "ERBB2", "IDH1", "KIT",
                "KRAS", "MET", "NRAS", "PIK3CA", "PTEN",
                "RB1", "RET", "SMAD4", "TP53", "VHL"
            ]
        )

        variant_type = st.selectbox(
            "Variant Type",
            [
                "Frameshift",
                "Missense",
                "Nonsense",
                "Splice_Site",
                "Synonymous"
            ]
        )

    with col2:
        population_af = st.number_input(
            "Population AF",
            min_value=0.0,
            max_value=0.495646,
            value=0.01,
            format="%.6f"
        )

        cadd_score = st.number_input(
            "CADD Score",
            min_value=0.0,
            max_value=40.0,
            value=20.0
        )

        sift = st.selectbox(
            "SIFT",
            ["deleterious", "tolerated"]
        )

        polyphen = st.selectbox(
            "PolyPhen",
            [
                "benign",
                "possibly_damaging",
                "probably_damaging"
            ]
        )

    submitted = st.form_submit_button(
        "Predict Clinical Significance"
    )

# Prediction
if submitted:

    new_data = pd.DataFrame([{
        "Chromosome": chromosome,
        "Position": position,
        "Gene": gene,
        "Variant_Type": variant_type,
        "Population_AF": population_af,
        "CADD_Score": cadd_score,
        "SIFT": sift,
        "PolyPhen": polyphen
    }])

    try:
        prediction = model.predict(new_data)[0]

        st.success("Prediction Completed!")

        st.subheader("Predicted Clinical Significance")

        st.header(f"🔬 {prediction}")

        st.write("Entered Variant Information:")
        st.dataframe(new_data, use_container_width=True)

    except Exception as error:
        st.error(f"Prediction failed: {error}")
