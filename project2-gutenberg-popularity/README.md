# What Makes a Project Gutenberg Book Popular?

[Open the notebook in Google Colab](https://colab.research.google.com/github/240183011-boop/portfolio/blob/main/project2-gutenberg-popularity/notebook.ipynb)

**Team project** with Aisultan Sultangaziyev, Khamza Azamatuly and Diana Akhmet.

**My role:** I did the exploratory data analysis and the statistical tests: the summary statistics,
the charts of downloads, languages, authors, title length and time online, and the three hypothesis
tests on language, title length and time online. My teammates built the web scraper, cleaned the data
and made the machine learning model, the text analysis and the dashboard.

## Question
Project Gutenberg is a free online library of public-domain books. Which simple features of a
book (language, title length, how long it has been on the site, the mood of its title) are
linked to how often it is downloaded? Can these features predict how popular a book is?

## Data
- Source: collected with our own web scraper from gutenberg.org on 24 April 2026:
  the 5,000 most downloaded books.
- One row is one book. Raw data: 5,000 rows and 9 variables (title, author, language, subject,
  category, release date, downloads, page address, collection time).
- After cleaning: 4,853 books and 17 columns, including new features.
- Downloads = downloads in the last 30 days. Release date = the date the e-book was added
  to Project Gutenberg (not when the book was first published).

## Method
- **Web scraping** (requests, BeautifulSoup): search pages sorted by downloads, then each
  book's page, with a pause of about one second between requests.
- **Cleaning:** removed 147 duplicates, removed the author's name from the end of titles,
  converted types, flagged outliers (books with far more downloads than the typical range,
  using the interquartile range rule) and created new features
  (year added, days online, title length, popularity tier).
- **Exploratory analysis:** summary statistics, skewness and 8 plots.
- **Hypothesis tests:** Welch t-test and Mann-Whitney test (English vs other books), Pearson
  and Spearman correlations (title length, days online). The rank-based tests were added
  because downloads are very skewed.
- **Machine learning:** random forest predicting the popularity tier (4 equal groups),
  compared with random guessing.
- **Text analysis:** word cloud of subjects and title sentiment with TextBlob.
- **Dashboard:** an interactive Streamlit app (`app.py`) to filter and explore the books.

## Main result
Popularity is very uneven: *Frankenstein* had 146,193 downloads in 30 days, while half of the books
had fewer than 4,197. Simple information about a book explains almost none of this: English books have
a higher average only because of a few best-sellers (the medians are almost the same and the
Mann-Whitney test finds no difference, p = 0.43), title length and title mood show no meaningful link,
and time on the site has only a weak positive link (r = 0.15). The random forest predicts the popularity
tier correctly for 27% of books, close to the 25% of random guessing.

![Distribution of downloads of the 5,000 most popular Gutenberg books](downloads_distribution.png)

*Most books have 3,000-6,000 downloads in 30 days, but a few best-sellers have more than 100,000,
which pulls the mean (6,001) far above the median (4,197).*

## What I learned
With very skewed data, a t-test on means can be driven by a few extreme values, so it is worth
checking medians and rank-based tests too. A model that is 94% accurate on training data but
only 27% on new data has memorized noise, so test accuracy must always be compared with a
simple baseline.

## How to run
- **Notebook:** open it in Google Colab (link above) and choose **Runtime → Run all**. Locally:
  `pip install pandas numpy matplotlib seaborn scipy scikit-learn requests beautifulsoup4 wordcloud textblob`
  and run all cells. The saved data is used, so no scraping is needed; to collect the data again,
  set `RUN_SCRAPER = True` (takes about 2 hours).
- **Dashboard:** `pip install streamlit plotly`, then run `streamlit run app.py` in this folder.

## Files
- `notebook.ipynb`: full code, runs from top to bottom
- `gutenberg_raw_5000.csv`: raw data from the scraper
- `gutenberg_cleaned.csv`: cleaned data, created by the notebook
- `app.py`: Streamlit dashboard
- `downloads_distribution.png`: the key plot, saved by the notebook
