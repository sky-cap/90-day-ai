# Day 1 Active Recall

1. What is a DataFrame?
A dataframe is essentially a database, like a spreadsheet in python. Containing rows (records) and columns ( features and labels)

2. What is the difference between a feature and a label?
 a feature is something that a ML system uses to predict an outcome. A label is something that is trying to be predicted. 

3. Why do we need to clean missing values before training a model?
Messy or inaccurate data creates an inaccurate AI model.

4. What does this line do?

df["passed"] = df["passed"].map({"yes": 1, "no": 0})
this line changes the answer from yes to 1 and from no to 0 (boolean)

5. What does df.describe() show?
This shows mathematical stats on the answers such as mean, min, max, std and percentile ranges

6. What is one way this dataset could cause a bad machine learning model?
this dataset has missing information that would skew the mathematical results and therefore throw off the prediction analysis of the model. 