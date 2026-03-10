import pandas as pd
import matplotlib.pyplot as plt

columns = ['engine_id','cycle','op1','op2','op3'] + \
          [f'sensor_{i}' for i in range(1,22)]

train = pd.read_csv("dataset/train_FD001.txt", sep=" ", header=None)
train = train.dropna(axis=1)
train.columns = columns

engine1 = train[train.engine_id==1]

plt.plot(engine1["cycle"],engine1["sensor_11"])

plt.xlabel("Cycle")
plt.ylabel("Sensor 11")

plt.title("Engine Sensor Degradation")

plt.show()
