# Predicting High Income with Logistic Regression

[Open the notebook in Google Colab](https://colab.research.google.com/github/240183011-boop/portfolio/blob/main/project1-income-logistic/notebook.ipynb)

## Question
Can we predict whether a person earns more than \$50,000 a year using
personal information such as age, education, marital status and hours of work?
Which of these factors are most strongly linked to high income?

## Data
- Source: Adult Census Income dataset from OpenML
  (https://www.openml.org/search?type=data&name=adult), version 2.
- One row is one person from the 1994 US Census.
- After removing 52 duplicate rows: 48,790 rows and 12 input variables
  (age, education level, marital status, occupation, hours per week and others)
  plus the income target.
- Target: income above \$50K (1) or not (0). About 24% of people earn more
  than \$50K, so the two groups are not equal in size.
- The data is downloaded automatically by the notebook, so no file is included.

## Method
- Cleaning: filled missing values with "Unknown", removed duplicates,
  dropped columns that repeat other information or are not personal characteristics,
  and grouped native country into 3 groups.
- Split the data into 70% for training and 30% for testing.
- Simple model: logistic regression with the 2 features most related to
  income, to explain the results easily.
- Full model: logistic regression with all features, to get the best predictions.
- Compared three penalty strengths (regularization) to check for overfitting.

## Main result
The full model correctly classifies 85.4% of people in the test set. Always
guessing "earns \$50K or less" would give 76.1%, so the model is clearly
better. However, it finds only about 61% of the people who really earn
more than \$50K (2,124 of 3,504). In the simple model, being married and having
a higher education level are both linked to higher income (a link, not proof of cause).
The penalty strength made almost no difference, so the model does not overfit.

![Confusion matrix of the full model on the test set](confusion_matrix.png)

*How the full model's predictions compare with people's real income on the test set
(14,637 people). Most errors are "missed" high earners: 1,380 people who earn more
than \$50K were predicted to earn less.*

## What I learned
Accuracy alone can look good when one group is much bigger than the other,
so it is important to compare with a simple baseline and to look at how
well the smaller group is found.

## How to run
Open the notebook in Google Colab (link above) and choose **Runtime → Run all**.
To run it on your own computer, install the packages with
`pip install numpy pandas scikit-learn matplotlib` and run all cells.
The notebook needs an internet connection to download the data.

## Files
- `notebook.ipynb`: full code, runs from top to bottom
- `confusion_matrix.png`: the key plot, saved by the notebook
