import pandas as pd

df = pd.read_csv("clean_hotel_booking.csv")

print("Rows in dataset:", len(df))
print("Columns:", df.columns.tolist())
print("Average lead_time:", round(df["lead_time"].mean(), 2))
