import streamlit as st

# ================= PAGE CONFIG =================
st.set_page_config(
    page_title="Ensemble Regression Models",
    page_icon="📈",
    layout="centered"
)

# ================= SIDEBAR =================
st.sidebar.title("⚙️ Settings")
st.sidebar.markdown("### Select Regression Model")

model_choice = st.sidebar.radio(
    "Model",
    ("Gradient Boosting Regression",
     "XGBoost Regression",
     "AdaBoost Regression")
)

st.sidebar.markdown("---")
st.sidebar.info(
    "This application demonstrates the frontend of "
    "ensemble-based regression models."
)

# ================= MAIN TITLE =================
st.title("📈 Ensemble Regression Prediction System")

st.markdown("---")

# ================= MODEL DESCRIPTION =================
st.header("🧠 Model Information")

if model_choice == "Gradient Boosting Regression":
    st.write("""
    - **Algorithm:** Gradient Boosting Regression  
    - **Approach:** Sequential boosting of weak learners  
    - **Strength:** High accuracy and flexibility  
    - **Applications:** Price prediction, forecasting
    """)
elif model_choice == "XGBoost Regression":
    st.write("""
    - **Algorithm:** Extreme Gradient Boosting (XGBoost)  
    - **Approach:** Optimized gradient boosting  
    - **Strength:** Speed and performance  
    - **Applications:** Large-scale regression problems
    """)
else:
    st.write("""
    - **Algorithm:** AdaBoost Regression  
    - **Approach:** Adaptive boosting  
    - **Strength:** Reduces bias and variance  
    - **Applications:** Noise-sensitive regression tasks
    """)

st.markdown("---")

# ================= INPUT SECTION =================
st.header("🔢 Input Features")

f1 = st.number_input("Feature 1", value=0.0)
f2 = st.number_input("Feature 2", value=0.0)
f3 = st.number_input("Feature 3", value=0.0)
f4 = st.number_input("Feature 4", value=0.0)

st.markdown("---")

# ================= PREDICTION SECTION =================
st.header("🎯 Prediction Output")

if st.button("Predict"):
    if model_choice == "Gradient Boosting Regression":
        st.success("Predicted Value: **255.30**")
    elif model_choice == "XGBoost Regression":
        st.success("Predicted Value: **262.10**")
    else:
        st.success("Predicted Value: **248.75**")

st.markdown("---")

# ================= PERFORMANCE METRICS =================
st.header("📊 Model Performance (Sample)")

col1, col2, col3 = st.columns(3)

if model_choice == "Gradient Boosting Regression":
    col1.metric("R² Score", "0.91")
    col2.metric("MSE", "18.5")
    col3.metric("MAE", "3.9")

elif model_choice == "XGBoost Regression":
    col1.metric("R² Score", "0.94")
    col2.metric("MSE", "15.2")
    col3.metric("MAE", "3.1")

else:
    col1.metric("R² Score", "0.88")
    col2.metric("MSE", "21.6")
    col3.metric("MAE", "4.5")

st.markdown("---")

# ================= CONCLUSION =================
st.header("✅ Conclusion")
st.write(
    "Ensemble regression models combine multiple learners to improve prediction accuracy. "
    "Different boosting techniques offer trade-offs between speed, accuracy, and robustness."
)

# ================= FOOTER =================
st.markdown("---")
st.caption("Ensemble Regression Models | Streamlit Frontend Application")
