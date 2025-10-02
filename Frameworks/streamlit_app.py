import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud

# Load data
@st.cache_data
def load_data(path):
    df = pd.read_csv(path, low_memory=False)
    df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
    df['publish_year'] = df['publish_time'].dt.year
    df['abstract_word_count'] = df['abstract'].fillna("").apply(lambda x: len(x.split()))
    return df

df = load_data(r'C:\Users\HP\Desktop\python\Frameworks_Assignment\Frameworks\metadata.csv')

# App title
st.title("COVID-19 Research Papers Analysis")

# Sidebar filters
years = df['publish_year'].dropna().astype(int).unique()
selected_year = st.sidebar.slider('Select publication year', int(years.min()), int(years.max()), (2019, 2021))

# Filter data by year
filtered_df = df[(df['publish_year'] >= selected_year[0]) & (df['publish_year'] <= selected_year[1])]

# Show dataframe sample
st.write(f"Showing papers published between {selected_year[0]} and {selected_year[1]}")
st.dataframe(filtered_df[['publish_year', 'title', 'journal']].sample(10))

# Publications per year plot
pubs_per_year = filtered_df['publish_year'].value_counts().sort_index()
fig, ax = plt.subplots()
pubs_per_year.plot(kind='bar', ax=ax)
ax.set_title("Number of Publications per Year")
ax.set_xlabel("Year")
ax.set_ylabel("Number of Papers")
st.pyplot(fig)

# Top journals
top_journals = filtered_df['journal'].value_counts().head(10)
st.subheader("Top 10 Journals")
st.bar_chart(top_journals)

# Word cloud of titles
st.subheader("Word Cloud of Paper Titles")
title_text = " ".join(filtered_df['title'].dropna().astype(str).tolist())
wordcloud = WordCloud(width=800, height=400, background_color='white').generate(title_text)

fig2, ax2 = plt.subplots(figsize=(10, 5))
ax2.imshow(wordcloud, interpolation='bilinear')
ax2.axis('off')
st.pyplot(fig2)
