import pickle
import pandas as pd

# load trained model
model = pickle.load(open("engine_model.pkl","rb"))

# feature names used during training
features = [
'sensor_2','sensor_3','sensor_4','sensor_7',
'sensor_11','sensor_12','sensor_15',
'sensor_17','sensor_20','sensor_21'
]

# sample sensor values
sample_values = [[641.82,1589.7,1400.6,554.36,
                  47.47,521.66,2388.1,8138.62,
                  8.4195,0.03]]

# convert to dataframe
sample = pd.DataFrame(sample_values, columns=features)

# predict RUL
prediction = model.predict(sample)

print("Predicted Remaining Useful Life:", round(prediction[0],2), "cycles")
