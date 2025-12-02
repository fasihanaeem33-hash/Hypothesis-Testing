import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats
from statsmodels.stats.weightstats import ztest

st.title("Cookie Cats Gamerounds Statistical Analysis")

uploaded_file = st.file_uploader("Upload cookie_cats.csv.zip", type=['zip', 'csv'])

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.subheader("Dataset Preview")
    st.write(df.head())

    sample_data = df["sum_gamerounds"]
    population_mean = st.number_input("Enter population mean to compare:", value=10)

    st.subheader("Descriptive Statistics")
    st.write(df.describe())

    # T-test
    t_stat, t_p = stats.ttest_1samp(sample_data, population_mean)

    # Z-test
    z_stat, z_p = ztest(sample_data, value=population_mean)

    st.subheader("Hypothesis Test Results")
    st.write(f"T-test: t = {t_stat:.3f}, p = {t_p:.5f}")
    st.write(f"Z-test: z = {z_stat:.3f}, p = {z_p:.5f}")

    # Plot
    st.subheader("Distribution Plot")
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.hist(sample_data, bins=20, edgecolor='black')
    ax.axvline(sample_data.mean(), color='red', linestyle='--', label='Sample Mean')
    ax.axvline(population_mean, color='green', linestyle='--', label='Population Mean')
    ax.legend()
    st.pyplot(fig)
