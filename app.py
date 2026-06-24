import streamlit as st
import pandas as pd

st.set_page_config(page_title="Past Paper Analyzer", layout="wide")

st.title("📊 Past Paper Performance Analyzer")

uploaded_file = st.file_uploader(
    "Upload your CSV file",
    type=["csv"]
)

if uploaded_file is not None:

    # Read CSV
    df = pd.read_csv(uploaded_file)

    st.subheader("Data Preview")
    st.dataframe(df.head())

    st.subheader("Select X-Axis")

    x_axis = st.selectbox(
        "Choose the column that identifies each paper",
        df.columns
    )

    # Check required columns exist
    if "%" in df.columns and "Percentage for A" in df.columns:

        st.divider()

        # Graph 1
        st.subheader("📈 My Scores")

        score_data = df.set_index(x_axis)["%"]

        st.line_chart(score_data)

        st.divider()

        # Graph 2
        st.subheader("🎯 A Grade Threshold")

        threshold_data = df.set_index(x_axis)["Percentage for A"]

        st.line_chart(threshold_data)

        st.divider()

        # Graph 3
        st.subheader("📊 Difference from A Threshold")

        df["Difference"] = df["%"] - df["Percentage for A"]

        difference_data = df.set_index(x_axis)["Difference"]

        st.bar_chart(difference_data)

        st.success(
            "Positive values mean you scored above the A boundary. "
            "Negative values mean you scored below it."
        )

    else:
        st.error(
            "Your CSV must contain columns named '%' and 'Percentage for A'"
        )

else:
    st.info("💡 Upload a CSV file to begin.")
