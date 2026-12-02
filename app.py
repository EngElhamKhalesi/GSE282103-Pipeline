import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

st.set_page_config(page_title="GSE282103 Cancer Vaccine & Gene Pipeline", layout="wide")

st.title("🔬 GSE282103 RNA-seq Analysis & Immune Prioritization Pipeline")
st.markdown("**Researcher & Lead Developer:** Elham Khalesi (الهام خالصی)")

st.info("Exploratory gene expression prioritization pipeline based on GSE282103 (siSOWAHA vs siNC).")

# بارگذاری یا استفاده از داده موجود
uploaded_file = st.file_uploader("Upload new gene expression matrix (CSV)", type=["csv"])

data_file = None
if uploaded_file is not None:
    data_file = uploaded_file
elif os.path.exists("data/GSE282103_gene_count_matrix.csv"):
    data_file = "data/GSE282103_gene_count_matrix.csv"
elif os.path.exists("GSE282103_gene_count_matrix.csv"):
    data_file = "GSE282103_gene_count_matrix.csv"
elif os.path.exists("outputs/GSE282103_differential_expression.csv"):
    data_file = "outputs/GSE282103_differential_expression.csv"
elif os.path.exists("GSE282103_differential_expression.csv"):
    data_file = "GSE282103_differential_expression.csv"

if data_file:
    df = pd.read_csv(data_file)
    st.subheader("📊 Gene Expression Dataset Preview")
    st.dataframe(df.head(20), use_container_width=True)

    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🌋 Volcano Plot")
        if os.path.exists("outputs/GSE282103_volcano.jpg"):
            st.image("outputs/GSE282103_volcano.jpg", use_column_width=True)
        elif os.path.exists("GSE282103_volcano.jpg"):
            st.image("GSE282103_volcano.jpg", use_column_width=True)
        else:
            st.write("Volcano plot image not found in root, running live plot...")
            if 'log2FC' in df.columns and 'p_value' in df.columns:
                fig, ax = plt.subplots()
                ax.scatter(df['log2FC'], -np.log10(df['p_value']), color='teal', alpha=0.6)
                ax.set_xlabel("log2 Fold Change")
                ax.set_ylabel("-log10(p-value)")
                ax.set_title("Volcano Plot (siSOWAHA vs siNC)")
                st.pyplot(fig)

    with col2:
        st.subheader("🛡️ Immune-Focus Hits")
        if os.path.exists("outputs/GSE282103_immune_focus.jpg"):
            st.image("outputs/GSE282103_immune_focus.jpg", use_column_width=True)
        elif os.path.exists("GSE282103_immune_focus.jpg"):
            st.image("GSE282103_immune_focus.jpg", use_column_width=True)
        else:
            st.write("Immune focus plot will appear here.")

    st.subheader("📄 Download Scientific Reports")
    for pdf_name in [
        "GSE282103_statistical_analysis_Elham_Khalesi.pdf",
        "GSE282103_immune_report_Elham_Khalesi.pdf",
        "GSE282103_analysis_report_Elham_Khalesi.pdf"
    ]:
        pdf_path = os.path.join("outputs", pdf_name) if os.path.exists(os.path.join("outputs", pdf_name)) else pdf_name
        if os.path.exists(pdf_path):
            with open(pdf_path, "rb") as f:
                st.download_button(label=f"📥 Download {pdf_name}", data=f, file_name=pdf_name, mime="application/pdf")
else:
    st.warning("No CSV data found. Please upload a file to run the pipeline.")
