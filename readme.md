# CORD-19 Dataset Analysis - Documentation

## Overview
This project analyzes the CORD-19 research dataset metadata, which contains information about COVID-19 and coronavirus-related academic papers.

## Key Findings
1. **Publication Trends**: COVID-19 research publications increased dramatically in 2020, with thousands of papers published.
2. **Journal Distribution**: A few journals published the majority of COVID-19 research papers.
3. **Abstract Length**: Most abstracts are between 150-300 words in length.
4. **Research Focus**: Common terms in titles include "COVID", "coronavirus", "pandemic", and "health".

## Challenges Faced
1. **Data Size**: The original dataset is large (>200,000 rows), requiring efficient processing.
2. **Missing Values**: Many columns had significant missing data, requiring careful handling.
3. **Date Formatting**: Publication dates were in various formats, requiring custom parsing.

## How to Run
1. Install requirements: `pip install pandas matplotlib seaborn wordcloud streamlit`
2. Download metadata.csv from Kaggle
3. Run analysis: `python cord19_analysis.py`
4. Launch Streamlit app: `streamlit run app.py`

## Files Created
- `cord19_analysis.py`: Data loading, cleaning, and visualization
- `app.py`: Streamlit web application
- `cleaned_metadata.csv`: Processed dataset
- `cord19_analysis.png`: Summary visualizations

## Reflection
This project provided hands-on experience with:
- Handling real-world, messy datasets
- Data cleaning and preprocessing
- Creating informative visualizations
- Building interactive web applications with Streamlit

The analysis revealed interesting patterns in COVID-19 research publication trends, which could be valuable for researchers studying the scientific response to the pandemic.