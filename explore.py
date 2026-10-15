# explore.py
# Loading and previewing our flight data 

import pandas as pd

# Load the data
df = pd.read_csv(
    'data_2023_jan.csv' ,
    sep=',',
    header=0,
    low_memory=False
)

# Give columns proper names 

df.columns = [
    'FlightDate', 'Airline', 'Origin', 'Dest', 'DepDelay', 'ArrDelay', 'Cancelled', 'CancellationCode', 'Diverted', 'Distance', 'CarrierDelay', 'WeatherDelay', 'NASDelay', 'SecurityDelay', 'LateAircraftDelay', 'DivAirportLandings'
]

# Basic Overview 

print("total flights:", len(df))
print("Columns:", df.columns.tolist())
print("\nFirst 3 rows : ")
print(df.head(3))

# Quick Stats
print("\nKey statistics:")
print(df[['DepDelay', 'ArrDelay', 'Cancelled', 'Diverted']].describe())


