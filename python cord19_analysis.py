# cord19_analysis.py
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
import re
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Set plotting style
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

print("Loading CORD-19 metadata...")
try:
    # Load the dataset
    df = pd.read_csv('metadata.csv', low_memory=False)
    print("Dataset loaded successfully!")
    
    # Display basic information
    print(f"\nDataset shape: {df.shape}")
    print("\nFirst 5 rows:")
    print(df.head())
    
    print("\nDataset columns:")
    print(df.columns.tolist())
    
    print("\nDataset info:")
    print(df.info())
    
    # Check for missing values
    print("\nMissing values by column:")
    missing_values = df.isnull().sum()
    print(missing_values[missing_values > 0])
    
except FileNotFoundError:
    print("Error: metadata.csv file not found. Please download it from Kaggle.")
    print("URL: https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge")
except Exception as e:
    print(f"Error loading dataset: {e}")






    # Create a copy for cleaning
df_clean = df.copy()

# Handle missing values
print("\nCleaning data...")

# Fill missing abstracts with empty string
df_clean['abstract'] = df_clean['abstract'].fillna('')

# Extract year from publish_time
def extract_year(date_str):
    try:
        if pd.isna(date_str):
            return np.nan
        # Try to extract year from various date formats
        if isinstance(date_str, str):
            # Look for 4-digit year pattern
            year_match = re.search(r'(\d{4})', date_str)
            if year_match:
                return int(year_match.group(1))
        return np.nan
    except:
        return np.nan

df_clean['year'] = df_clean['publish_time'].apply(extract_year)

# Calculate abstract word count
df_clean['abstract_word_count'] = df_clean['abstract'].apply(
    lambda x: len(str(x).split()) if pd.notna(x) else 0
)

# Filter out papers with no year or before 2019 (COVID-19 relevant)
df_clean = df_clean[df_clean['year'] >= 2019]

print(f"After cleaning, dataset shape: {df_clean.shape}")
print(f"Earliest year: {df_clean['year'].min()}")
print(f"Latest year: {df_clean['year'].max()}")

# Save cleaned dataset for Streamlit app
df_clean.to_csv('cleaned_metadata.csv', index=False)
print("Cleaned dataset saved as 'cleaned_metadata.csv'")



# Analysis and visualization
print("\nPerforming analysis and creating visualizations...")

# Create a figure with multiple subplots
fig, axes = plt.subplots(2, 2, figsize=(15, 12))
fig.suptitle('CORD-19 Dataset Analysis', fontsize=16, fontweight='bold')

# 1. Publications over time
year_counts = df_clean['year'].value_counts().sort_index()
axes[0, 0].bar(year_counts.index, year_counts.values, color='skyblue')
axes[0, 0].set_title('Number of Publications by Year')
axes[0, 0].set_xlabel('Year')
axes[0, 0].set_ylabel('Number of Publications')
axes[0, 0].tick_params(axis='x', rotation=45)

# 2. Top journals
top_journals = df_clean['journal'].value_counts().head(10)
axes[0, 1].barh(range(len(top_journals)), top_journals.values, color='lightgreen')
axes[0, 1].set_yticks(range(len(top_journals)))
axes[0, 1].set_yticklabels(top_journals.index)
axes[0, 1].set_title('Top 10 Journals by Publication Count')
axes[0, 1].set_xlabel('Number of Publications')

# 3. Abstract word count distribution
axes[1, 0].hist(df_clean['abstract_word_count'], bins=50, color='lightcoral', alpha=0.7)
axes[1, 0].set_title('Distribution of Abstract Word Count')
axes[1, 0].set_xlabel('Word Count')
axes[1, 0].set_ylabel('Frequency')
axes[1, 0].set_xlim(0, 500)  # Limit x-axis for better visualization

# 4. Word cloud of titles
# Combine all titles
all_titles = ' '.join(df_clean['title'].dropna().values)
wordcloud = WordCloud(width=800, height=400, background_color='white').generate(all_titles)
axes[1, 1].imshow(wordcloud, interpolation='bilinear')
axes[1, 1].set_title('Word Cloud of Paper Titles')
axes[1, 1].axis('off')

plt.tight_layout()
plt.savefig('cord19_analysis.png', dpi=300, bbox_inches='tight')
plt.show()

# Additional analysis
print("\nAdditional Insights:")
print(f"Total papers: {len(df_clean)}")
print(f"Papers with abstracts: {len(df_clean[df_clean['abstract'].str.len() > 0])}")
print(f"Average abstract length: {df_clean['abstract_word_count'].mean():.2f} words")

# Top sources
top_sources = df_clean['source_x'].value_counts().head(5)
print("\nTop 5 sources:")
for source, count in top_sources.items():
    print(f"  {source}: {count} papers")