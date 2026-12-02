# Predicting High Income with Logistic Regression

## Question
Can we predict whether a person earns more than $50,000 a year using
personal information such as age, education, marital status and hours of work?
Which of these factors are most strongly linked to high income?

## Data
- Source: Adult Census Income dataset from OpenML
  (https://www.openml.org/search?type=data&name=adult), version 2.
- One row is one person from the 1994 US Census.
- After removing 52 duplicate rows: 48,790 rows and 12 variables
  (age, education, marital status, occupation, hours per week and others).
- Target: income above $50K (1) or not (0). About 24% of people earn more
  than $50K, so the two groups are not equal in size.
- The data is downloaded automatically by the notebook, so no file is included.

## Method
- Cleaning: filled missing values with "Unknown", removed duplicates,
  dropped columns that repeat other information, and grouped
  native country into 3 groups.
- Split the data into 70% for training and 30% for testing.
- Simple model: logistic regression with the 2 features most related to
  income, to explain the results easily.
- Full model: logistic regression with all features, to get the best predictions.
- Compared three penalty strengths (regularization) to check for overfitting.

## Main result
The full model correctly classifies 85.4% of people in the test set. Always
guessing "earns less than $50K" would give 76.1%, so the model is clearly
better. However, it finds only about 61% of the people who really earn
more than $50K. In the simple model, being married and having more years of
education are both linked to higher income (a link, not proof of cause).
The penalty strength made almost no difference, so the model does not overfit.

## What I learned
Accuracy alone can look good when one group is much bigger than the other,
so it is important to compare with a simple baseline and to look at how
well the smaller group is found.

## Files
- `notebook.ipynb`: full code, runs from top to bottom
