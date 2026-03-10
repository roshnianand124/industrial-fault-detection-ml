import pandas as pd

# column names
columns = ['engine_id','cycle','op1','op2','op3'] + \
          [f'sensor_{i}' for i in range(1,22)]

# load dataset
train = pd.read_csv(
    "dataset/train_FD001.txt",
    sep=" ",
    header=None
)

# remove empty columns
train = train.dropna(axis=1)

# assign column names
train.columns = columns


# -------- STEP 6 STARTS HERE --------

# find max cycle for each engine
max_cycle = train.groupby("engine_id")["cycle"].max()

# merge with original data
train = train.merge(
    max_cycle.to_frame(name='max_cycle'),
    left_on="engine_id",
    right_index=True
)

# calculate Remaining Useful Life
train["RUL"] = train["max_cycle"] - train["cycle"]

# -------- STEP 6 ENDS HERE --------


# print result
print(train[['engine_id','cycle','RUL']].head())


features = [
'sensor_2','sensor_3','sensor_4','sensor_7',
'sensor_11','sensor_12','sensor_15',
'sensor_17','sensor_20','sensor_21'
]

X = train[features]

y = train["RUL"]
