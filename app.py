import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from crew_setup import crew

st.title("Multi Agent Business Intelligence System")

uploaded_file = st.file_uploader(
    "Upload CSV File",
    type=["csv"]
)

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.subheader("Dataset Preview")

    st.dataframe(df.head())

    st.subheader("Dataset Information")

    st.write(f"Rows: {df.shape[0]}")
    st.write(f"Columns: {df.shape[1]}")

    st.subheader("Visualization")

    numeric_columns = df.select_dtypes(include="number").columns

    selected_column = st.selectbox(
        "Select Column",
        numeric_columns
    )

    fig, ax = plt.subplots()

    ax.hist(df[selected_column])

    st.pyplot(fig)

    st.subheader("AI Analysis")

if st.button("Run AI Analysis"):

    data_summary = df.head(20).to_string()

    with st.spinner("Agents are working..."):

        result = crew.kickoff(
            inputs={
                "dataset_summary": data_summary
            }
        )

    st.success("Analysis Completed!")

    st.write(result)