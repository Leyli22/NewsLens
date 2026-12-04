# NewsLens
**Comparing News Coverage Across Sources**

## Project Overview

NewsLens is a programming project that compares news articles from different sources covering the same events. It explores how news outlets may emphasize different details and present the same event from different perspectives.

The project combines semantic similarity analysis with qualitative textual analysis to examine similarities and differences in news coverage.

## Research Question

How can semantic text analysis help compare news coverage of the same events across different sources and identify differences that deserve closer examination?

## Dataset

The dataset contains **9 news articles** from three international news sources:

- BBC
- CNN
- Reuters

The articles cover three events:

1. Ebola outbreak
2. Russia–Ukraine peace talks in Abu Dhabi
3. US midterm elections

The dataset is stored in `data/articles.csv`.

## Methodology

### 1. Data Collection

Articles were selected from BBC, CNN, and Reuters. Their article IDs, sources, titles, dates, events, URLs, and selected text excerpts were recorded in a CSV dataset.

### 2. Semantic Similarity Analysis

Python and the Sentence Transformers library are used to generate text embeddings with the `all-MiniLM-L6-v2` model.

Cosine similarity is then calculated to compare the semantic similarity of article pairs covering the same event.

### 3. Visualization

The pairwise similarity results are saved in `data/similarity_results.csv`.

A grouped bar chart is generated and saved as `data/similarity_chart.png` to compare the similarity scores between the three news sources across the selected events.

### 4. Qualitative Textual Analysis

The articles are also compared qualitatively to identify differences in:

- Main topics and details emphasized
- Editorial focus and framing
- The way political, social, and health-related aspects are presented

## Tools and Libraries

- Python
- Sentence Transformers
- scikit-learn
- matplotlib
- CSV

## Key Findings

The preliminary analysis shows that articles covering the same event can have different levels of semantic similarity.

The textual analysis also indicates that BBC, CNN, and Reuters sometimes emphasize different aspects of the same event.

These results illustrate why numerical similarity scores should be considered alongside qualitative examination.

## Limitations

The analysis uses selected text excerpts rather than the complete articles. Differences in excerpt length and content may influence similarity scores.

Semantic similarity does not establish whether an article is true or false, nor does it independently prove media bias. The results should support further human interpretation rather than automatic judgments.

## Project Status

The dataset, semantic similarity calculations, CSV results, grouped bar chart, and preliminary qualitative textual analysis have been completed.

Further interpretation and final project documentation remain.