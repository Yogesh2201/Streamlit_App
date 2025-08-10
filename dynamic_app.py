import streamlit as st
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import warnings

warnings.filterwarnings("ignore", category=UserWarning, module="matplotlib")

# Set the default Seaborn theme
sns.set_theme(style="whitegrid")

# Slidebar for navigation

st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Select Page:",
    ["Welcome","Univariate Analysis", "Bivariate Analysis","Multivariate Analysis"],
    key="navigation"
)

# Welcome Page
if page =="Welcome":
    st.title("Welcome to the data Analysis Appication ")
    st.write(
        """
        This application is designed for dynamic data visualization and analysis using your uploaded dataset. It supports:

        - **Univariate Analysis:** Single-variable exploration.
        - **Bivariate Analysis:** Explore relationships between two variables.
        - **Multivariate Analysis:** Advanced insights involving multiple variables.

        ### Features include:
        - Interactive visualizations.
        - Seamless data upload and processing.
        - Advanced plots with custom options.

        Navigate through the sidebar options to begin your journey! 📊
        """
    )

if page != "Welcome":
    st.sidebar.title("Upload Dataset")
    uploaded_file = st.sidebar.file_uploader("Upload your CSV file here",  type=["csv"], key="uploader")

    if uploaded_file:
        data =pd.read_csv(uploaded_file)
        st.sidebar.success("Dataset Loaded Successfully!")
    else:
        st.sidebar.info("Please upload a daat set to proceed.")
        st.stop()


    
    






# git config --global user.name "Yogesh2201"
# git config --global user.email "youremail@example.com"

