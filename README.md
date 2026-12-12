# Price Prediction Using Linear Regression

A Streamlit web app that trains a linear regression model on any CSV file you upload, then predicts values from inputs you enter. You don't need to write any code.

## Features

- **Upload a CSV** from the sidebar and preview the data.
- **Choose features and a target** with multiselect menus.
- **Train a model automatically** with scikit-learn's `LinearRegression`, using an 80/20 train/test split.
- **Evaluate the model** with Mean Squared Error, Mean Absolute Error and R² score.
- **Check the residuals** in a scatter plot of predicted vs. actual values.
- **Predict new values**: enter your own numbers for each feature and click **Predict**.

## Tech stack

- [Streamlit](https://streamlit.io/): web interface
- [pandas](https://pandas.pydata.org/): data loading
- [scikit-learn](https://scikit-learn.org/): model training and metrics
- [Matplotlib](https://matplotlib.org/): plotting

## Getting started

1. **Clone the repository**

   ```bash
   git clone https://github.com/mmohamed-23/Price-Prediction-Using-Linear-Regression.git
   cd Price-Prediction-Using-Linear-Regression
   ```

2. **Install the dependencies**

   ```bash
   pip install -r requirements.txt
   ```

3. **Run the app**

   ```bash
   streamlit run firstapp_copy.py
   ```

   The app opens in your browser at http://localhost:8501.

## How to use it

1. Upload a CSV file from the sidebar.
2. Under **Select Features**, pick the input columns.
3. Under **Select Target**, pick the column you want to predict.
4. Read the metrics and the residual plot.
5. Enter new values in the sidebar and click **Predict**.

> **Note:** Linear regression works only with numeric columns. Don't select text columns such as `Address` as features or target.

## Sample datasets

The repository includes two datasets you can try:

| File | Rows | Suggested target | Suggested features |
|------|------|------------------|--------------------|
| `USA_Housing (1).csv` | 5,000 | `Price` | `Avg. Area Income`, `Avg. Area House Age`, `Avg. Area Number of Rooms`, `Avg. Area Number of Bedrooms`, `Area Population` |
| `advertising (1).csv` | 1,000 | `Daily Internet Usage` | `Daily Time Spent on Site`, `Age`, `Area Income` |

## Project structure

```
├── firstapp_copy.py        # Streamlit app
├── requirements.txt        # Python dependencies
├── USA_Housing (1).csv     # Sample dataset: house prices
└── advertising (1).csv     # Sample dataset: advertising
```
