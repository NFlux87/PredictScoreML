import pandas as pd
import numpy as np
import streamlit as st
import plotly.express as px

# Ai
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression

df = pd.read_csv("./data/Hours_and_Scores.csv")



X = (df["Hours"].to_numpy()).reshape(25,1)
y = df["Scores"].to_numpy()

# Split Data for Train and Test
X_train, X_test, y_train, y_test = train_test_split(X, y,test_size= 0.25)

scale = StandardScaler()


# this Algorithm Don't need to scaled
# it take a while to make it work btw :(
# X_train_scaled = scale.fit_transform(X_train)
# x_test_scaled = scale.transform(X_test)

model = LinearRegression()
model.fit(X_train, y_train)

st.title("Predict Score form Hour of Study")

with st.form("Input Hour of Study",
            enter_to_submit= False
    ):

    st.write("Enter Your Anwser")
    # Get number_input
    h_input = st.number_input("How many Hour have you study on class max(9): ",
                              min_value= 0,
                              max_value= 9)

    # Create Submit Button
    summitted = st.form_submit_button("Submit")
    # Make onpress submit button
    if summitted:
        st.markdown("\n <br>This is Score you haved get on exam", unsafe_allow_html= True)

        score = model.predict(np.array([[h_input]]))[0]
        if score < 0:
            score = 0
        elif score > 100:
            score = 100
        
        st.write(f"Score: {score:.2f}")


fig = px.scatter(
    df,
    x= "Hours",
    y= "Scores"
)
st.plotly_chart(fig)


