import streamlit as st
import numpy as np
import pickle
# load model
import os
import subprocess
import pickle

# check if model exists
if not os.path.exists("engine_model.pkl"):
    subprocess.run(["python", "train_model.py"])

model = pickle.load(open("engine_model.pkl","rb"))

st.title("Industrial Equipment Fault Detection System")

st.write("Enter sensor readings to predict Remaining Useful Life of the engine")

# sensor inputs
sensor_2 = st.number_input("Sensor 2", value=0.0)
sensor_3 = st.number_input("Sensor 3", value=0.0)
sensor_4 = st.number_input("Sensor 4", value=0.0)
sensor_7 = st.number_input("Sensor 7", value=0.0)
sensor_11 = st.number_input("Sensor 11", value=0.0)
sensor_12 = st.number_input("Sensor 12", value=0.0)
sensor_15 = st.number_input("Sensor 15", value=0.0)
sensor_17 = st.number_input("Sensor 17", value=0.0)
sensor_20 = st.number_input("Sensor 20", value=0.0)
sensor_21 = st.number_input("Sensor 21", value=0.0)

if st.button("Predict Engine Life"):

    input_data = np.array([[sensor_2, sensor_3, sensor_4,
                            sensor_7, sensor_11, sensor_12,
                            sensor_15, sensor_17, sensor_20,
                            sensor_21]])

    prediction = model.predict(input_data)

    st.success(f"Predicted Remaining Life: {prediction[0]:.2f} cycles")

    if prediction[0] < 30:
        st.error("⚠ High Failure Risk")

    elif prediction[0] < 80:
        st.warning("Maintenance Recommended")

    else:
        st.info("Engine is Healthy")
