# ===============================
# Part 1: Load & Explore Data (Sample2 Version)

import os
import sys
import pandas as pd

# Build path to CSV
HERE = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(HERE, "metadata_sample2.csv")  # <-- smallest sample

try:
    # Load dataset
    df = pd.read_csv(CSV_PATH, low_memory=False)

    # 1. First few rows
    print("🔹 First 5 rows:")
    print(df.head())

    # 2. Shape of dataset
    print("\n🔹 Dataset shape (rows, columns):", df.shape)

    # 3. Data types of columns
    print("\n🔹 Column data types:")
    print(df.dtypes.head(15))

    # 4. Missing values
    print("\n🔹 Missing values per column:")
    print(df.isnull().sum().head(15))

    # 5. Basic statistics
    print("\n🔹 Descriptive statistics:")
    print(df.describe())

except FileNotFoundError:
    print(f"Error: could not find 'metadata_sample2.csv' at {CSV_PATH}")
    sys.exit(2)
except Exception as e:
    print("An error occurred while reading the CSV:", str(e))
    sys.exit(1)


# ===============================
# Part 2: Data Cleaning & Prep (Sample2 Version)

columns_to_keep = ["title", "abstract", "publish_time", "authors", "journal", "source_x"]
df_clean = df[columns_to_keep].copy()

# Drop rows where critical info is missing
df_clean = df_clean.dropna(subset=["title", "abstract", "publish_time"])

# Convert publish_time to datetime
df_clean["publish_time"] = pd.to_datetime(df_clean["publish_time"], errors="coerce")
df_clean = df_clean.dropna(subset=["publish_time"])

# Extract publication year
df_clean["year"] = df_clean["publish_time"].dt.year

# Abstract word count
df_clean["abstract_word_count"] = df_clean["abstract"].apply(lambda x: len(str(x).split()))

print("\n🔹 Shape after cleaning:", df_clean.shape)
print("🔹 Years covered:", df_clean['year'].min(), "to", df_clean['year'].max())
print("🔹 Average abstract word count:", round(df_clean['abstract_word_count'].mean(), 2))


# ===============================
# Part 3: Analysis & Visualization (Sample2 Version)

import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter
from wordcloud import WordCloud

sns.set_style("whitegrid")

# 1. Number of publications per year
year_counts = df_clean["year"].value_counts().sort_index()

plt.figure(figsize=(10,5))
sns.lineplot(x=year_counts.index, y=year_counts.values, marker="o")
plt.title("Number of Publications per Year")
plt.xlabel("Year")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("Publications.png")
plt.show()

# 2. Top journals by publication count
top_journals = df_clean["journal"].value_counts().head(10)

plt.figure(figsize=(10,6))
sns.barplot(x=top_journals.values, y=top_journals.index, palette="viridis")
plt.title("Top 10 Journals by Publications")
plt.xlabel("Number of Papers")
plt.ylabel("Journal")
plt.tight_layout()
plt.savefig("Top-Journals.png")
plt.show()

# 3. Most frequent words in titles
title_words = " ".join(df_clean["title"].dropna().astype(str)).lower().split()
common_words = Counter(title_words).most_common(20)
print("\n🔹 20 Most Common Words in Titles:")
for word, count in common_words:
    print(f"{word}: {count}")

# 4. Word cloud of titles
wordcloud = WordCloud(width=800, height=400, background_color="white").generate(" ".join(df_clean["title"].dropna()))

plt.figure(figsize=(12,6))
plt.imshow(wordcloud, interpolation="bilinear")
plt.axis("off")
plt.title("Word Cloud of Paper Titles")
plt.tight_layout()
plt.savefig("wordcloud.png")
plt.show()

# 5. Distribution of papers by source
plt.figure(figsize=(10,6))
sns.countplot(y="source_x", data=df_clean, order=df_clean["source_x"].value_counts().head(10).index, palette="coolwarm")
plt.title("Top 10 Sources of Publications")
plt.xlabel("Count")
plt.ylabel("Source")
plt.tight_layout()
plt.savefig("Sources.png")
plt.show()


# ===============================
# Part 4: Streamlit App (Sample2 Version)

import streamlit as st

# Load cleaned sample2 data
@st.cache_data
def load_data():
    HERE = os.path.dirname(os.path.abspath(__file__))
    sample_csv_path = os.path.join(HERE, "metadata_sample2.csv")  # <-- smallest sample
    df = pd.read_csv(sample_csv_path, low_memory=False)
    df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")
    df["year"] = df["publish_time"].dt.year
    df = df.dropna(subset=["title", "abstract", "year"])
    return df

try:
    df = load_data()
except FileNotFoundError:
    st.error("Could not find 'metadata_sample2.csv' in the same folder as this app.\n"
             "Place the CSV next to app.py or update the path in the code.")
    st.stop()
except Exception as e:
    st.error(f"An error occurred loading the data: {e}")
    st.stop()

# --- Sidebar ---
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["Dataset Overview", "Publication Trends", "Journals & Sources", "Word Analysis"])

# --- Page 1: Dataset Overview ---
if page == "Dataset Overview":
    st.title("CORD-19 Metadata Explorer (Sample2)")
    st.write("This app explores a small sample (300 rows) of COVID-19 research papers from the CORD-19 dataset.")

    st.subheader("Dataset Snapshot")
    st.write(df.head())

    st.subheader("Dataset Shape")
    st.write(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")

    st.subheader("Column Info")
    st.write(df.dtypes)

# --- Page 2: Publication Trends ---
elif page == "Publication Trends":
    st.title("Publication Trends Over Time")
    year_counts = df["year"].value_counts().sort_index()

    fig, ax = plt.subplo
