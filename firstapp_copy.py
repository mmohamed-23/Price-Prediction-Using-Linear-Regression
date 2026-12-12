# pip install streamlit

# linear regression,logistic regression , svm > how user will use any of those
import streamlit as st
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error
import matplotlib.pyplot as plt

st.title("Price Prediction Using Linear Regression")

st.sidebar.header("Configurations")

# file uploader object
upload_file = st.sidebar.file_uploader("Please Upload ur file", type=["csv"])
if upload_file is not None:
    data = pd.read_csv(upload_file)

    st.write("Uploaded Data", data)
    try:
        features = st.sidebar.multiselect("Select Features", data.columns)
        columns_ignore = data.drop(features, axis=1)
        target = st.sidebar.multiselect("Select Target", columns_ignore.columns)
        # st.write(features)
        # st.write(target)

        df_features = data[features]
        df_target = data[target]
        # st.write(df_features)
        # st.write(df_target)
        Xtrain, Xtest, ytrain, ytest = train_test_split(df_features, df_target, test_size=0.2)
        model = LinearRegression()
        model.fit(Xtrain, ytrain)

        y_pred = model.predict(Xtest)

        st.write("Mean Squared Error", mean_squared_error(y_pred, ytest))
        st.write("Mean Abs Error", mean_absolute_error(y_pred, ytest))
        st.write("r2 score", r2_score(y_pred, ytest))

        st.subheader("Residual check")
        fig, ax = plt.subplots()
        ax.scatter(y_pred, ytest)
        ax.set_xlabel("Measure")
        ax.set_ylabel("Prediction")
        st.pyplot(fig)
        st.write("you could try it by urself!")

        input_data = {}

        for feature in features:
            input_data[feature] = st.sidebar.number_input(f"Input{feature}", value=float(data[feature].mean()))

        user_input_df = pd.DataFrame([input_data])

        st.write("ur Input for new house", user_input_df)
        if st.button("Predict"):
            predict_price = model.predict(user_input_df)
            st.write("predict_price for the new house", predict_price)
    except:
        st.error("u should select features&target first")
else:
    st.error("Please Upload file before read")
    # print("Error")
