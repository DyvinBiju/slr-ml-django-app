import pandas as pd
from sklearn.linear_model import LinearRegression
import pickle

df = pd.read_csv("screen_time_vs_battery_regression_dataset.csv")

X = df[['Screen_Time_Hours']]
y = df['Battery_Used_Percent']

model = LinearRegression()
model.fit(X,y)

pickle.dump(model, open("model.pkl","wb"))

print("Model saved successfully")