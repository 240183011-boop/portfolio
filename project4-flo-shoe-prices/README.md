# Shoe Prices and Discounts in the FLO Online Store (Kazakhstan)

[Open the notebook in Google Colab](https://colab.research.google.com/github/240183011-boop/portfolio/blob/main/project4-flo-shoe-prices/notebook.ipynb)

**Team project** with Alpamys Kalym, Yernar Tashkenbay, Dinmukhammed Akhmet and Laila Mukhambetova.

**My role:** I did all of the analysis and made all of the charts: prices, discounts, gender groups,
colors, brands and shoe types (sections 4-9 of the notebook), including the finding that boots are
discounted less often in December. My teammates built the web scraper and the data cleaning.

## Question
How are shoes priced and discounted in the online store of FLO, a shoe retailer in Kazakhstan?
Which groups of products (women's, men's or kids' shoes, colors, brands, shoe types) are the most
common, the most expensive and the most often on sale?

## Data
- Source: collected with our own web scraper (requests, BeautifulSoup) from the shoe catalog
  at flo.com.kz on 10 December 2025.
- One row is one product: name, brand, current price and discount. Prices are in Kazakhstani tenge (KZT).
- Raw data: 6,429 rows and 4 variables; after removing duplicates: 4,303 products.
- After cleaning: 10 columns, including color, shoe type, gender group, price before the discount
  and the amount saved, all extracted from the product names.
- Files: `flo_shoes_data.csv` (raw data) and `flo_shoes_clean.csv` (cleaned data, created by the notebook).

## Method
- **Web scraping** of the catalog pages. Pages after the last one repeat the first page, which
  created 2,126 duplicate rows; they are removed.
- **Cleaning:** prices and discounts converted from text to numbers; color, shoe type and gender group
  found in the Russian product names with keyword lists, then translated to English.
- **Exploratory analysis:** summary statistics, group comparisons (medians, share of products on sale)
  and 9 charts for prices, discounts, gender groups, colors, brands and shoe types.

## Main result
FLO sells mostly affordable shoes: half cost less than 13,990 KZT and 72.5% less than 20,000 KZT.
80% of products are on sale, with a median discount of 36% (median saving 7,240 KZT). Kids' shoes
are the cheapest (median 8,990 KZT) and unisex shoes the most expensive (31,990 KZT); black and white
make up 60% of the catalog. In December, boots are on sale much less often (56-62%) than sandals and
low-cut shoes (92%), which suggests that discounts follow the season.

![Share of products on sale by shoe type](discount_share_by_type.png)

*Share of products on sale in the 10 most common shoe types. Boots (brown), which are in season in
December, are discounted less often than the average of all products (dashed line).*

## What I learned
Web data often needs more cleaning than analysis: the product details were hidden inside the names,
and the order of the keyword checks mattered (teen products were first counted as kids' products
because their names also contain a kids' word). It is also important to check the scraped data
itself: pages after the last catalog page repeated the first page and created 2,126 duplicates.

## How to run
Open the notebook in Google Colab (link above) and choose **Runtime → Run all**. Locally:
`pip install pandas numpy matplotlib seaborn requests beautifulsoup4` and run all cells.
The saved data is used; to collect new data, set `RUN_SCRAPER = True` (the results will change,
because the catalog changes every day).

## Files
- `notebook.ipynb`: full code, runs from top to bottom
- `flo_shoes_data.csv`: raw data from the scraper
- `flo_shoes_clean.csv`: cleaned data, created by the notebook
- `discount_share_by_type.png`: the key plot, saved by the notebook
