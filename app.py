import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Data Analytics Project",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Data Analytics Project")
st.write("This application contains all five Data Analytics tasks.")

# Sidebar
task = st.sidebar.selectbox(
    "Select Task",
    (
        "Home",
        "Task 1 - Data Cleaning",
        "Task 2 - Exploratory Data Analysis",
        "Task 3 - Data Visualization",
        "Task 4 - Customer Data Analysis",
        "Task 5 - Web Data Extraction"
    )
)

# ---------------- HOME ------------------

if task == "Home":

    st.header("Welcome")
    st.write("""
This Streamlit application contains:

- Task 1 : Data Cleaning
- Task 2 : Exploratory Data Analysis
- Task 3 : Data Visualization
- Task 4 : Customer Data Analysis
- Task 5 : Web Data Extraction
""")

# ---------------- TASK 1 ------------------

elif task == "Task 1 - Data Cleaning":

    st.header("Task 1 : Data Cleaning")

    df = pd.read_csv("cleaned_titanic.csv")

    st.subheader("Dataset")
    st.dataframe(df)

    st.subheader("Shape")
    st.write(df.shape)

    st.subheader("Columns")
    st.write(df.columns.tolist())

    st.subheader("Missing Values")
    st.write(df.isnull().sum())

# ---------------- TASK 2 ------------------

elif task == "Task 2 - Exploratory Data Analysis":

    st.header("Task 2 : Exploratory Data Analysis")

    df = pd.read_csv("cleaned_titanic.csv")

    st.subheader("Statistical Summary")

    st.write(df.describe())

    st.subheader("Correlation")

    st.write(df.corr(numeric_only=True))

# ---------------- TASK 3 ------------------

elif task == "Task 3 - Data Visualization":

    st.header("Task 3 : Data Visualization")

    df = pd.read_csv("cleaned_titanic.csv")

    st.subheader("Passenger Count by Class")

    fig, ax = plt.subplots(figsize=(7,5))

    df["Pclass"].value_counts().sort_index().plot(
        kind="bar",
        ax=ax
    )

    ax.set_xlabel("Passenger Class")
    ax.set_ylabel("Count")

    st.pyplot(fig)

# ---------------- TASK 4 ------------------

elif task == "Task 4 - Customer Data Analysis":

    st.header("Task 4 : Customer Data Analysis")

    df = pd.read_csv("Books_Data_Cleaned.csv")

    st.subheader("Dataset")

    st.dataframe(df.head())

    st.subheader("Dataset Shape")

    st.write(df.shape)

    st.subheader("Columns")

    st.write(df.columns.tolist())

# ---------------- TASK 5 ------------------

elif task == "Task 5 - Web Data Extraction":

    st.header("Task 5 : Web Data Extraction")

    st.success("Web Scraping Task Completed Successfully.")

    st.write("""
This task extracts data from a website using Python libraries such as:

- requests
- BeautifulSoup
- pandas

The extracted data can be saved into CSV files for further analysis.
""")