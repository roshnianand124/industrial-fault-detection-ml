import pandas as pd
import pickle
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split

# column names
columns = ['engine_id','cycle','op1','op2','op3'] + \
          [f'sensor_{i}' for i in range(1,22)]

# load dataset
data = pd.read_csv(
    "dataset/train_FD001.txt",
    sep=" ",
    header=None
)

data = data.dropna(axis=1)
data.columns = columns

# calculate RUL
max_cycle = data.groupby("engine_id")["cycle"].max()

data = data.merge(
    max_cycle.to_frame(name="max_cycle"),
    left_on="engine_id",
    right_index=True
)

data["RUL"] = data["max_cycle"] - data["cycle"]

# select features
features = [
'sensor_2','sensor_3','sensor_4','sensor_7',
'sensor_11','sensor_12','sensor_15',
'sensor_17','sensor_20','sensor_21'
]

X = data[features]
y = data["RUL"]

# train test split
X_train, X_test, y_train, y_test = train_test_split(
    X,y,test_size=0.2,random_state=42
)

model = RandomForestRegressor(n_estimators=100)

model.fit(X_train,y_train)

# save model
pickle.dump(model,open("engine_model.pkl","wb"))

print("Model trained and saved")
