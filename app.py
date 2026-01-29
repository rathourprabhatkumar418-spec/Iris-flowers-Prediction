import streamlit as st
import numpy as np
import pickle

with open("iris_model.pkl","rb") as f:
    model = pickle.load(f)

st.title("🌸 Iris Flower Prediction App")

speal_length = st.slider("Sepal Length (cm)", 1.0, 8.0)
sepal_width = st.slider("Sepal Width (cm)", 1.0, 8.0)
petal_length = st.slider("Petal Length (cm)", 1.0, 8.0) 
petal_width = st.slider("Petal Width (cm)", 1.0, 8.0) 

if st.button("Prediction"):
    input_data = np.array([[speal_length, sepal_width, petal_length, petal_width]])
    prediction = model.predict(input_data)
    species=['setosa', 'versicolor', 'virginica']
    st.success(f"The Predicted Iris Species is: {species[prediction[0]]}") 

st.sidebar.title("About")
st.sidebar.write("Created by: *Prabhat Kumar Rathour*")

st.markdown(
    "<hr><center>© 2026 | Prabhat Kumar Rathour</center>",
    unsafe_allow_html=True
)