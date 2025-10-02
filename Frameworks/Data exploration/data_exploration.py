# data_exploration.py

# === Imports ===
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
from collections import Counter
import re

# === Load Data ===
try:
    df = pd.read_csv(r'C:\Users\HP\Desktop\python\Frameworks_Assignment\Frameworks\metadata.csv', low_memory=False)
    print("✅ Data loaded successfully!")
except FileNotFoundError:
    print("❌ Error: metadata.csv not found. Please make sure it's in the current directory.")
    exit()

# === Basic Exploration ===
print("\n=== Data Overview ===")
print("Shape of DataFrame:", df.shape)
print("\nData types:\n", df.dtypes)
print("\nMissing values per column:\n", df.isnull().sum())
print("\nStatistical summary:\n", df.describe())

# === Data Cleaning ===
# Drop columns with more than 80% missing values
missing_cols = df.columns[df.isnull().mean() >= 0.8]
df_cleaned = df.drop(columns=missing_cols)
print("\nDropped columns with >80% missing values:", missing_cols.tolist())

# Drop rows without title or publish_time
df_cleaned = df_cleaned.dropna(subset=['title', 'publish_time'])

# Convert publish_time to datetime
df_cleaned['publish_time'] = pd.to_datetime(df_cleaned['publish_time'], errors='coerce')

# Drop rows with invalid dates
df_cleaned = df_cleaned.dropna(subset=['publish_time'])

# Extract publish year
df_cleaned['publish_year'] = df_cleaned['publish_time'].dt.year

# Add abstract word count
df_cleaned['abstract_word_count'] = df_cleaned['abstract'].fillna('').apply(lambda x: len(x.split()))

print("\n✅ Data cleaned successfully.")
print("Cleaned DataFrame shape:", df_cleaned.shape)
print("Remaining columns:", df_cleaned.columns.tolist())

# === Save Cleaned Data (Optional) ===
df_cleaned.to_csv("metadata_cleaned.csv", index=False)
print("📁 Cleaned data saved as metadata_cleaned.csv")

# === Data Analysis ===

# 1. Papers per Year
papers_per_year = df_cleaned['publish_year'].value_counts().sort_index()
print("\n=== Publications per Year ===")
print(papers_per_year)

# 2. Top Journals
top_journals = df_cleaned['journal'].value_counts().head(10)
print("\n=== Top 10 Journals ===")
print(top_journals)

# 3. Most Frequent Words in Titles
all_titles = ' '.join(df_cleaned['title'].dropna()).lower()
words = re.findall(r'\b\w+\b', all_titles)
stopwords = set(['the', 'and', 'of', 'in', 'to', 'a', 'for', 'on', 'with', 'by', 'an', 'from', 'at', 'as', 'is'])
filtered_words = [word for word in words if word not in stopwords]
word_counts = Counter(filtered_words).most_common(20)
print("\n=== Top 20 Words in Titles ===")
for word, count in word_counts:
    print(f"{word}: {count}")

# === Visualizations ===

# 1. Publications per Year (Line Plot)
plt.figure(figsize=(10, 5))
sns.lineplot(x=papers_per_year.index, y=papers_per_year.values)
plt.title("Publications Per Year")
plt.xlabel("Year")
plt.ylabel("Number of Papers")
plt.tight_layout()
plt.show()

# 2. Top Journals (Bar Plot)
plt.figure(figsize=(8, 5))
top_journals.plot(kind='barh', color='skyblue')
plt.title("Top Journals Publishing COVID-19 Research")
plt.xlabel("Number of Papers")
plt.tight_layout()
plt.show()

# 3. Word Cloud of Titles
title_text = ' '.join(df_cleaned['title'].dropna())
wc = WordCloud(width=800, height=400, background_color='white').generate(title_text)
plt.figure(figsize=(10, 5))
plt.imshow(wc, interpolation='bilinear')
plt.axis('off')
plt.title("Word Cloud of Paper Titles")
plt.tight_layout()
plt.show()

# 4. Source Distribution (Bar Plot)
if 'source_x' in df_cleaned.columns:
    top_sources = df_cleaned['source_x'].value_counts().head(10)
    plt.figure(figsize=(8, 5))
    top_sources.plot(kind='barh', color='orange')
    plt.title("Top Sources of Publications")
    plt.xlabel("Count")
    plt.tight_layout()
    plt.show()
else:
    print("\n⚠️ 'source_x' column not found in cleaned data.")

