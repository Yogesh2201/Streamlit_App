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

