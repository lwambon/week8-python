# app.py
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

# Set page config
st.set_page_config(
    page_title="CORD-19 Data Explorer",
    page_icon=":microscope:",
    layout="wide"
)

# Load cleaned data
@st.cache_data
def load_data():
    return pd.read_csv('cleaned_metadata.csv')

df = load_data()

# Title and description
st.title("CORD-19 Research Dataset Explorer")
st.write("""
This application provides an interactive exploration of the CORD-19 dataset,
which contains metadata about COVID-19 and related coronavirus research papers.
""")

# Sidebar filters
st.sidebar.header("Filters")
year_range = st.sidebar.slider(
    "Select year range",
    int(df['year'].min()),
    int(df['year'].max()),
    (2020, 2021)
)

min_word_count = st.sidebar.slider(
    "Minimum abstract word count",
    0,
    500,
    50
)

# Filter data based on selections
filtered_df = df[
    (df['year'] >= year_range[0]) & 
    (df['year'] <= year_range[1]) &
    (df['abstract_word_count'] >= min_word_count)
]

# Display metrics
col1, col2, col3 = st.columns(3)
col1.metric("Total Papers", len(filtered_df))
col2.metric("Average Abstract Length", f"{filtered_df['abstract_word_count'].mean():.1f} words")
col3.metric("Earliest Publication", int(filtered_df['year'].min()))

# Tabs for different visualizations
tab1, tab2, tab3, tab4 = st.tabs([
    "Publications Over Time", 
    "Top Journals", 
    "Abstract Analysis",
    "Sample Data"
])

with tab1:
    st.header("Publications Over Time")
    year_counts = filtered_df['year'].value_counts().sort_index()
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.bar(year_counts.index, year_counts.values, color='skyblue')
    ax.set_xlabel('Year')
    ax.set_ylabel('Number of Publications')
    ax.set_title('Publications by Year')
    st.pyplot(fig)

with tab2:
    st.header("Top Journals")
    top_journals = filtered_df['journal'].value_counts().head(10)
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.barh(range(len(top_journals)), top_journals.values, color='lightgreen')
    ax.set_yticks(range(len(top_journals)))
    ax.set_yticklabels(top_journals.index)
    ax.set_xlabel('Number of Publications')
    ax.set_title('Top 10 Journals by Publication Count')
    st.pyplot(fig)

with tab3:
    st.header("Abstract Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Word cloud of titles
        st.subheader("Word Cloud of Titles")
        all_titles = ' '.join(filtered_df['title'].dropna().values)
        wordcloud = WordCloud(width=400, height=300, background_color='white').generate(all_titles)
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.imshow(wordcloud, interpolation='bilinear')
        ax.axis('off')
        st.pyplot(fig)
    
    with col2:
        # Abstract length distribution
        st.subheader("Abstract Length Distribution")
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.hist(filtered_df['abstract_word_count'], bins=30, color='lightcoral', alpha=0.7)
        ax.set_xlabel('Word Count')
        ax.set_ylabel('Frequency')
        ax.set_title('Distribution of Abstract Word Count')
        st.pyplot(fig)

with tab4:
    st.header("Sample Data")
    st.dataframe(filtered_df[['title', 'journal', 'year', 'abstract_word_count']].head(20))

# Additional information
st.sidebar.header("About")
st.sidebar.info("""
This app analyzes the CORD-19 dataset, which contains metadata about 
COVID-19 and coronavirus research papers. The data is from the 
[Kaggle CORD-19 Challenge](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge).
""")