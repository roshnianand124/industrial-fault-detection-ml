# Industrial Equipment Fault Detection System

## Overview

Unexpected machine failures can cause major downtime and financial loss in industrial environments. Predictive maintenance helps prevent this by analyzing sensor data and predicting when a machine might fail.

This project builds a **machine learning-based predictive maintenance system** that estimates the **Remaining Useful Life (RUL)** of industrial engines using sensor data. The model is trained using the **NASA Turbofan Engine Degradation Dataset**, which contains real engine sensor measurements collected over operational cycles.

An interactive web interface built with **Streamlit** allows users to input sensor values and instantly receive predictions about the engine’s remaining operational life.

---

## Features

* Predicts **Remaining Useful Life (RUL)** of industrial engines
* Uses real-world **NASA turbofan engine sensor data**
* Machine learning model built using **Scikit-learn**
* Interactive **Streamlit web interface**
* Provides engine health indication (Healthy / Maintenance Needed / High Failure Risk)

---

## Project Structure

```
industrial-equipment-fault-detection

app.py
train_model.py
requirements.txt
README.md

dataset
   train_FD001.txt
```

---

## Dataset

The project uses the **NASA Turbofan Engine Degradation Dataset**, which contains simulated sensor data from aircraft engines operating over time.

Each engine is monitored through multiple sensors across several cycles until failure occurs. By analyzing the sensor patterns, the system learns how engine health degrades over time.

---

## How the System Works

1. Sensor data from the dataset is loaded and preprocessed.
2. Remaining Useful Life (RUL) is calculated for each engine cycle.
3. A machine learning model is trained to learn patterns between sensor readings and engine degradation.
4. The trained model predicts remaining life based on new sensor inputs.
5. Users interact with the model through a Streamlit web interface.

---

## Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Streamlit

---

## Installation

Install required libraries:

```
pip install -r requirements.txt
```

---

## Running the Project

First train the model:

```
python train_model.py
```

Then start the web application:

```
streamlit run app.py
```

The application will open in your browser.

---

## Application Preview

### Streamlit Interface

![Application Screenshot](app_demo.png)

---

## Example Prediction

Users enter sensor readings through the interface, and the system predicts the remaining operational cycles of the engine.

Example output:

```
Predicted Remaining Life: 72 cycles
Maintenance Recommended
```

---

## Future Improvements

* Allow users to upload engine datasets for automatic prediction
* Add visualization of engine degradation trends
* Deploy the application online for public access
* Implement deep learning models such as LSTM for time-series prediction

---

## Author

Roshni Anand
B.Tech Student 
Vellore Institute of Technology
